'use strict';

const express = require('express');
const _ = require('lodash');

const app = express();
const PORT = process.env.PORT || 8080;
const ORDERS_URL = process.env.ORDERS_URL || 'http://orders-api:8081';
const RECS_URL = process.env.RECS_URL || 'http://recommendations:8082';

async function getJson(url) {
  try {
    const res = await fetch(url, { signal: AbortSignal.timeout(3000) });
    return await res.json();
  } catch (err) {
    return null;
  }
}

function renderPage(orders, recs) {
  const orderRows = orders
    .map((o) => `<tr><td>${_.escape(o.id)}</td><td>${_.escape(o.item)}</td><td>${_.escape(o.quantity)}</td><td>$${_.escape(o.total)}</td></tr>`)
    .join('');
  const recItems = recs.map((r) => `<li>${_.escape(r.item)}</li>`).join('');
  return `<!doctype html>
<html>
<head><meta charset="utf-8"><title>Acme Shop</title>
<style>body{font-family:sans-serif;max-width:720px;margin:2rem auto}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;padding:6px;text-align:left}</style>
</head>
<body>
<h1>Acme Shop</h1>
<h2>Recent orders (Java Orders API)</h2>
<table><tr><th>Order</th><th>Item</th><th>Qty</th><th>Total</th></tr>${orderRows}</table>
<h2>Customers also bought (Python Recommendations)</h2>
<ul>${recItems}</ul>
</body>
</html>`;
}

app.get('/health', (req, res) => res.json({ status: 'ok' }));

app.get('/', async (req, res) => {
  const [orders, recs] = await Promise.all([
    getJson(`${ORDERS_URL}/orders`),
    getJson(`${RECS_URL}/recommendations`),
  ]);
  const sorted = _.sortBy(orders || [], 'total').reverse();
  res.type('html').send(renderPage(sorted, recs || []));
});

app.listen(PORT, () => console.log(`Storefront listening on ${PORT}`));
