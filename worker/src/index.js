/**
 * Stock Companion D1 API Worker
 * Provides a secure REST API to the D1 database
 */

export default {
  async fetch(request, env) {
    // CORS headers
    const corsHeaders = {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type, Authorization',
    };

    // Handle preflight
    if (request.method === 'OPTIONS') {
      return new Response(null, { headers: corsHeaders });
    }

    // Simple API key auth (set in Worker secrets)
    const authHeader = request.headers.get('Authorization');
    const apiKey = env.API_KEY;

    if (apiKey && authHeader !== `Bearer ${apiKey}`) {
      return new Response(JSON.stringify({ error: 'Unauthorized' }), {
        status: 401,
        headers: { ...corsHeaders, 'Content-Type': 'application/json' }
      });
    }

    const url = new URL(request.url);
    const path = url.pathname;

    try {
      let result;

      // ============ Watchlist Routes ============
      if (path === '/watchlist' && request.method === 'GET') {
        const { results } = await env.DB.prepare(
          'SELECT symbol, asset_type, added_at FROM watchlist ORDER BY added_at DESC'
        ).all();
        result = { data: results };
      }

      else if (path === '/watchlist' && request.method === 'POST') {
        const { symbol, asset_type = 'stock' } = await request.json();
        await env.DB.prepare(
          'INSERT OR IGNORE INTO watchlist (symbol, asset_type) VALUES (?, ?)'
        ).bind(symbol.toUpperCase(), asset_type).run();
        result = { success: true };
      }

      else if (path.startsWith('/watchlist/') && request.method === 'DELETE') {
        const symbol = path.split('/')[2];
        await env.DB.prepare('DELETE FROM watchlist WHERE symbol = ?')
          .bind(symbol.toUpperCase()).run();
        result = { success: true };
      }

      // ============ Holdings Routes ============
      else if (path === '/holdings' && request.method === 'GET') {
        const { results } = await env.DB.prepare(
          'SELECT symbol, quantity, avg_cost, asset_type FROM holdings'
        ).all();
        result = { data: results };
      }

      else if (path === '/holdings' && request.method === 'POST') {
        const { symbol, quantity, avg_cost, asset_type = 'stock' } = await request.json();
        await env.DB.prepare(`
          INSERT INTO holdings (symbol, quantity, avg_cost, asset_type)
          VALUES (?, ?, ?, ?)
          ON CONFLICT(symbol) DO UPDATE SET
          quantity = excluded.quantity,
          avg_cost = excluded.avg_cost
        `).bind(symbol.toUpperCase(), quantity, avg_cost, asset_type).run();
        result = { success: true };
      }

      else if (path.startsWith('/holdings/') && request.method === 'DELETE') {
        const symbol = path.split('/')[2];
        await env.DB.prepare('DELETE FROM holdings WHERE symbol = ?')
          .bind(symbol.toUpperCase()).run();
        result = { success: true };
      }

      // ============ Paper Trading Routes ============
      else if (path === '/paper/account' && request.method === 'GET') {
        const { results } = await env.DB.prepare(
          'SELECT cash_balance, starting_cash FROM paper_account WHERE id = 1'
        ).all();
        result = { data: results[0] || { cash_balance: 10000, starting_cash: 10000 } };
      }

      else if (path === '/paper/account' && request.method === 'POST') {
        const { cash_balance } = await request.json();
        await env.DB.prepare(
          'UPDATE paper_account SET cash_balance = ? WHERE id = 1'
        ).bind(cash_balance).run();
        result = { success: true };
      }

      else if (path === '/paper/reset' && request.method === 'POST') {
        await env.DB.prepare('DELETE FROM paper_trades').run();
        await env.DB.prepare(
          'UPDATE paper_account SET cash_balance = 10000 WHERE id = 1'
        ).run();
        result = { success: true };
      }

      else if (path === '/paper/trades' && request.method === 'GET') {
        const limit = url.searchParams.get('limit') || 50;
        const { results } = await env.DB.prepare(
          `SELECT symbol, action, quantity, price, executed_at
           FROM paper_trades ORDER BY executed_at DESC LIMIT ?`
        ).bind(parseInt(limit)).all();
        result = { data: results };
      }

      else if (path === '/paper/trades' && request.method === 'POST') {
        const { symbol, action, quantity, price, asset_type = 'stock' } = await request.json();
        await env.DB.prepare(`
          INSERT INTO paper_trades (symbol, action, quantity, price, asset_type)
          VALUES (?, ?, ?, ?, ?)
        `).bind(symbol.toUpperCase(), action.toUpperCase(), quantity, price, asset_type).run();
        result = { success: true };
      }

      else if (path === '/paper/positions' && request.method === 'GET') {
        const { results } = await env.DB.prepare(
          'SELECT symbol, action, quantity, price FROM paper_trades ORDER BY executed_at'
        ).all();

        // Calculate positions
        const positions = {};
        for (const trade of results) {
          if (!positions[trade.symbol]) {
            positions[trade.symbol] = { quantity: 0, total_cost: 0 };
          }
          if (trade.action === 'BUY') {
            positions[trade.symbol].total_cost += trade.quantity * trade.price;
            positions[trade.symbol].quantity += trade.quantity;
          } else {
            if (positions[trade.symbol].quantity > 0) {
              const avgCost = positions[trade.symbol].total_cost / positions[trade.symbol].quantity;
              positions[trade.symbol].total_cost -= trade.quantity * avgCost;
              positions[trade.symbol].quantity -= trade.quantity;
            }
          }
        }

        // Format output
        const finalPositions = {};
        for (const [symbol, data] of Object.entries(positions)) {
          if (data.quantity > 0.0001) {
            finalPositions[symbol] = {
              quantity: data.quantity,
              avg_cost: data.total_cost / data.quantity
            };
          }
        }
        result = { data: finalPositions };
      }

      // ============ Learning Progress Routes ============
      else if (path === '/learning' && request.method === 'GET') {
        const { results } = await env.DB.prepare(
          'SELECT topic, completed FROM learning_progress'
        ).all();
        const progress = {};
        for (const row of results) {
          progress[row.topic] = !!row.completed;
        }
        result = { data: progress };
      }

      else if (path === '/learning' && request.method === 'POST') {
        const { topic } = await request.json();
        await env.DB.prepare(`
          INSERT INTO learning_progress (topic, completed, completed_at)
          VALUES (?, 1, CURRENT_TIMESTAMP)
          ON CONFLICT(topic) DO UPDATE SET completed = 1, completed_at = CURRENT_TIMESTAMP
        `).bind(topic).run();
        result = { success: true };
      }

      // ============ Health Check ============
      else if (path === '/health') {
        result = { status: 'ok', timestamp: new Date().toISOString() };
      }

      // ============ 404 ============
      else {
        return new Response(JSON.stringify({ error: 'Not found' }), {
          status: 404,
          headers: { ...corsHeaders, 'Content-Type': 'application/json' }
        });
      }

      return new Response(JSON.stringify(result), {
        headers: { ...corsHeaders, 'Content-Type': 'application/json' }
      });

    } catch (error) {
      return new Response(JSON.stringify({ error: error.message }), {
        status: 500,
        headers: { ...corsHeaders, 'Content-Type': 'application/json' }
      });
    }
  }
};
