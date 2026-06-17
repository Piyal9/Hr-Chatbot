// HR Chatbot Frontend — fully updated for HRMS features
const API_URL = '/api/chat';
const RESET_URL = '/api/reset';
let sessionId = 'hr_web_' + Math.random().toString(36).substr(2, 10);
let isProcessingHelpRequest = false;

function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

function sendQuickMessage(message) {
    document.getElementById('messageInput').value = message;
    sendMessage();
}

async function sendMessage(messageText = null, skipAddUser = false) {
    const input = document.getElementById('messageInput');
    const message = messageText || input.value.trim();
    
    if (!message) return;
    
    if (!skipAddUser && !messageText) {
        addMessage(message, 'user');
    }
    if (!messageText) input.value = '';
    
    showTyping(true);
    
    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                message: message,
                session_id: sessionId
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        showTyping(false);
        addMessageWithResolution(data.response, data.intent);
        
    } catch (error) {
        console.error('HR Bot Error:', error);
        showTyping(false);
        addMessage('❌ Cannot connect to HR server. Please ensure backend is running (python app.py).', 'bot');
    }
}

function addMessageWithResolution(text, intent) {
    const messagesDiv = document.getElementById('messagesArea');
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message bot-message';
    
    // Beautify line breaks
    let formattedText = text.replace(/\n/g, '<br>');
    // Make bullet points nicer
    formattedText = formattedText.replace(/•/g, '•');
    
    const messageId = 'msg_' + Date.now() + '_' + Math.random();
    
    // Enhanced detection for solution messages (HR context)
    const isSolution = !text.includes('Hello') && !text.includes('Welcome') && 
                      (text.includes('Try these') || text.includes('steps') || 
                       text.includes('solutions') || text.includes('fix') ||
                       text.includes('How to') || text.includes('Process') ||
                       text.includes('To track') || text.includes('To reset') ||
                       text.includes('To cancel') || text.includes('apply for leave') ||
                       text.includes('Shift') || text.includes('Setup') ||
                       text.includes('download payslip') || text.includes('Salary') ||
                       (intent !== 'greeting' && intent !== 'thanks' && intent !== 'farewell' && text.length > 100));
    
    const hasContactInfo = text.includes('HR Support') || text.includes('📞') || text.includes('hr@') || text.includes('Employee ID');
    
    let resolutionHtml = '';
    if (isSolution && !hasContactInfo && !text.includes('Glad to hear') && !text.includes('resolved')) {
        resolutionHtml = `
            <div class="resolution-options" id="resolution-${messageId}">
                <button class="resolve-btn" onclick="markResolved('${messageId}')">✅ Yes, resolved</button>
                <button class="need-help-btn" onclick="requestHumanHelp('${messageId}')">🆘 Need HR assistance</button>
            </div>
            <div id="feedback-${messageId}" style="margin-top: 8px;"></div>
        `;
    }
    
    messageDiv.innerHTML = `
        <div class="message-content">
            ${formattedText}
            ${resolutionHtml}
        </div>
    `;
    
    messagesDiv.appendChild(messageDiv);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function addMessage(text, sender) {
    const messagesDiv = document.getElementById('messagesArea');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    let formattedText = text.replace(/\n/g, '<br>');
    
    messageDiv.innerHTML = `
        <div class="message-content">
            ${formattedText}
        </div>
    `;
    
    messagesDiv.appendChild(messageDiv);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function markResolved(messageId) {
    const resolutionDiv = document.getElementById(`resolution-${messageId}`);
    if (resolutionDiv) {
        const btns = resolutionDiv.querySelectorAll('button');
        btns.forEach(btn => {
            btn.disabled = true;
            btn.classList.add('disabled-btn');
        });
    }
    
    const feedbackDiv = document.getElementById(`feedback-${messageId}`);
    if (feedbackDiv) {
        feedbackDiv.innerHTML = `
            <div class="feedback-buttons">
                <button class="feedback-btn" onclick="sendFeedback(true, '${messageId}')">👍 Helpful</button>
                <button class="feedback-btn" onclick="sendFeedback(false, '${messageId}')">👎 Not Helpful</button>
            </div>
        `;
    }
    
    addMessage("✅ Glad your HR issue is resolved! Anything else I can help with?", 'bot');
}

function requestHumanHelp(messageId) {
    if (isProcessingHelpRequest) return;
    isProcessingHelpRequest = true;
    
    const resolutionDiv = document.getElementById(`resolution-${messageId}`);
    if (resolutionDiv) {
        const btns = resolutionDiv.querySelectorAll('button');
        btns.forEach(btn => {
            btn.disabled = true;
            btn.classList.add('disabled-btn');
        });
    }
    
    // This triggers the backend "need_help" intent which returns HR contact info
    sendMessage("I need help", true);
    
    setTimeout(() => {
        isProcessingHelpRequest = false;
    }, 2500);
}

function sendFeedback(isHelpful, messageId) {
    const feedbackDiv = document.getElementById(`feedback-${messageId}`);
    if (feedbackDiv) {
        const feedbackMsg = isHelpful ? 
            '✅ Thanks! We\'re glad the HR info was helpful.' : 
            '🙏 Feedback recorded. We\'ll improve HR assistance.';
        
        feedbackDiv.innerHTML = `<div style="font-size: 12px; color: #2d3748; margin-top: 6px; background:#eef2ff; padding:6px 10px; border-radius:18px;">${feedbackMsg}</div>`;
        
        const btns = feedbackDiv.querySelectorAll('.feedback-btn');
        btns.forEach(btn => {
            btn.disabled = true;
            btn.classList.add('disabled-btn');
        });
    }
}

function showTyping(show) {
    const indicator = document.getElementById('typingIndicator');
    if (show) {
        indicator.classList.add('active');
    } else {
        indicator.classList.remove('active');
    }
}

// Reset session command via 'reset' typed
async function resetSession() {
    try {
        await fetch(RESET_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ session_id: sessionId })
        });
        sessionId = 'hr_web_' + Math.random().toString(36).substr(2, 10);
        addMessage("🔄 Conversation reset. How can I help with HR topics?", 'bot');
    } catch(e) { 
        console.warn(e); 
    }
}

// Override sendMessage to detect "reset" command
const originalSend = sendMessage;
window.sendMessage = async function(messageText = null, skipAddUser = false) {
    const input = document.getElementById('messageInput');
    const msg = messageText || input.value.trim();
    if (msg.toLowerCase() === 'reset') {
        await resetSession();
        if (!messageText) input.value = '';
        return;
    }
    return originalSend(messageText, skipAddUser);
}.bind(this);

// Ensure proper binding
window.sendMessage = window.sendMessage.bind(window);