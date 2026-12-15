// Простой локальный сервер для предпросмотра сайта: node server.js
// Отдаёт только страницу и папку docs и слушает только этот компьютер:
// иначе backend/.env и база заявок были бы видны всем в домашней сети.
const http = require('http');
const fs = require('fs');
const path = require('path');

const port = 5174;
const docs = path.join(__dirname, 'docs') + path.sep;
const types = { '.html': 'text/html; charset=utf-8', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml' };

http.createServer((req, res) => {
  let urlPath;
  try { urlPath = decodeURIComponent(req.url.split('?')[0]); } catch { res.writeHead(400); return res.end('Bad request'); }
  const file = path.join(__dirname, urlPath === '/' ? 'index.html' : urlPath);
  const allowed = file === path.join(__dirname, 'index.html') || file.startsWith(docs);
  if (!allowed) { res.writeHead(404); return res.end('Not found'); }
  fs.readFile(file, (err, data) => {
    if (err) { res.writeHead(404); return res.end('Not found'); }
    res.writeHead(200, { 'Content-Type': types[path.extname(file)] || 'application/octet-stream' });
    res.end(data);
  });
}).listen(port, 'localhost', () => console.log(`Сайт: http://localhost:${port}`));
