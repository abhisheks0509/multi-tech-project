// frontend-node/index.js
const express = require('express');
const client = require('prom-client');

const app = express();
const counter = new client.Counter({
  name: 'node_requests_total',
  help: 'Total requests to Node.js service',
});

app.get('/', (req, res) => {
  counter.inc();
  res.send('Hello from Node.js!');
});

app.listen(3000, () => {
  console.log('Node.js app running on port 3000');
});

