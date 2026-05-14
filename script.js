async function sendMessage() {

  // Get what user typed
  const name    = document.getElementById('name').value;
  const email   = document.getElementById('email').value;
  const message = document.getElementById('message').value;

  // Check if fields are empty
  if (!name || !email || !message) {
    document.getElementById('response').textContent
    = '⚠️ Please fill all fields!';
    return;
  }

  // Show sending message
  document.getElementById('response').textContent
  = '⏳ Sending...';

  // Send data to backend
  const res = await fetch('http://localhost:3000/contact', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name, email, message })
  });

  // Get response from backend
  const data = await res.json();

  // Show response on screen
  document.getElementById('response').textContent = data.reply;

}