let chatMessages = [];

// Update time
function updateTime() {
    const now = new Date().toLocaleString('en-IN', { 
        timeZone: 'Asia/Kolkata',
        hour: '2-digit',
        minute: '2-digit'
    });
    document.getElementById('time').textContent = now;
}
setInterval(updateTime, 1000);
updateTime();

// Send message
async function sendMessage() {
    const msgInput = document.getElementById('msg');
    const nameInput = document.getElementById('name');
    const ageInput = document.getElementById('age');
    
    const message = msgInput.value.trim();
    if (!message) return;
    
    // Add user message
    addMessage(message, 'user');
    msgInput.value = '';
    
    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                message: message,
                name: nameInput.value || 'Citizen',
                age: ageInput.value || null
            })
        });
        
        const data = await response.json();
        addMessage(data.reply, 'bot');
    } catch (error) {
        addMessage('Sorry, I encountered an error. Please try again.', 'bot');
    }
    
    // Auto-scroll to bottom
    scrollToBottom();
}

// Add message to chat
function addMessage(message, sender) {
    chatMessages.push({ message, sender });
    const chat = document.getElementById('chat');
    chat.innerHTML = '';
    
    chatMessages.forEach(msg => {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${msg.sender}`;
        messageDiv.innerHTML = `
            <div class="${msg.sender === 'bot' ? 'bot-msg' : 'user-msg'}">
                ${msg.message}
            </div>
        `;
        chat.appendChild(messageDiv);
    });
}

// Quick ask
function quickAsk(query) {
    document.getElementById('msg').value = query;
    sendMessage();
}

// Clear chat
function clearChat() {
    chatMessages = [];
    document.getElementById('chat').innerHTML = '';
}

// Event listeners
document.getElementById('msg').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

// Auto-scroll
function scrollToBottom() {
    const chat = document.getElementById('chat');
    chat.scrollTop = chat.scrollHeight;
}

// Welcome message
window.onload = function() {
    setTimeout(() => {
        addMessage('नमस्ते! 🇮🇳 I\'m your Smart Govt Assistant. Ask me about documents or schemes!', 'bot');
    }, 500);
};