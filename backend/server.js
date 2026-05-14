// Import tools
const express  = require('express');
const cors     = require('cors');
const Database = require('better-sqlite3');

// Create server
const app = express();

// Create and connect to database
const db = new Database('portfolio.db');

// Create messages table if it doesn't exist
db.exec(`
  CREATE TABLE IF NOT EXISTS messages (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT,
    email     TEXT,
    message   TEXT,
    date      TEXT
  )
`);

// Allow frontend to talk to backend
app.use(cors());

// Understand JSON data
app.use(express.json());

// POST - Receive and save contact form message
app.post('/contact', (req, res) => {

  const { name, email, message } = req.body;

  // Save to database
  const insert = db.prepare(`
    INSERT INTO messages (name, email, message, date)
    VALUES (?, ?, ?, ?)
  `);

  insert.run(name, email, message, new Date().toLocaleString());

  console.log('✅ Message saved to database!');
  console.log('Name:'   , name);
  console.log('Email:'  , email);
  console.log('Message:', message);

  res.json({ reply: `Thanks ${name}! Your message has been saved!` });

});

// GET - View all saved messages
app.get('/messages', (req, res) => {

  const messages = db.prepare('SELECT * FROM messages').all();
  res.json(messages);

});

// Start server
app.listen(3000, () => {
  console.log('✅ Server is running on port 3000');
});