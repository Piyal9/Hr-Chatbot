from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS
import sys
import os

# Add the current directory to path for chatbot imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Now import chatbot modules
from chatbot.intent_handler import IntentHandler
from chatbot.response_generator import ResponseGenerator
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend integration

# Initialize chatbot components
intent_handler = IntentHandler()
response_generator = ResponseGenerator()

# Store conversation history (in production, use a database)
conversation_history = {}

# Get the absolute path to the current directory (chatbot-backend)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
logger.info(f"Base directory: {BASE_DIR}")

@app.route('/')
def index():
    """Serve the chatbot HTML interface"""
    # Try multiple possible locations
    possible_paths = [
        os.path.join(BASE_DIR, 'index.html'),                    # chatbot-backend/index.html
        os.path.join(BASE_DIR, '..', 'index.html'),              # Next_GEN/index.html (one level up)
        os.path.join(BASE_DIR, '..', 'HR-ChatBot', 'index.html'), # Next_GEN/HR-ChatBot/index.html
        os.path.join(BASE_DIR, 'HR-ChatBot', 'index.html'),       # chatbot-backend/HR-ChatBot/index.html
    ]
    
    for path in possible_paths:
        try:
            if os.path.exists(path):
                logger.info(f"Serving HTML file from: {path}")
                return send_file(path)
        except Exception as e:
            logger.warning(f"Could not serve {path}: {e}")
            continue
    
    # If no HTML file found, show error with debug info
    debug_info = []
    for path in possible_paths:
        debug_info.append(f"{path} - {'EXISTS' if os.path.exists(path) else 'NOT FOUND'}")
    
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>HR Chatbot - File Not Found</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                padding: 20px;
            }}
            .container {{
                background: white;
                border-radius: 20px;
                padding: 40px;
                max-width: 800px;
                text-align: center;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }}
            h1 {{ color: #1e3c72; margin-bottom: 20px; }}
            p {{ color: #666; line-height: 1.6; margin-bottom: 15px; }}
            code {{
                background: #f4f4f4;
                padding: 10px;
                display: block;
                border-radius: 8px;
                margin: 20px 0;
                text-align: left;
                font-family: monospace;
                font-size: 12px;
            }}
            .success {{ color: #2e7d32; font-weight: bold; }}
            .error {{ color: #c62828; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📄 HTML File Not Found</h1>
            <p>Current directory: {BASE_DIR}</p>
            <p>Searched locations:</p>
            <code>
                {chr(10).join(debug_info)}
            </code>
            <p class="success">✅ Backend API is running correctly!</p>
            <p class="error">⚠️ Please move index.html to: {BASE_DIR}</p>
        </div>
    </body>
    </html>
    """, 404

@app.route('/styles.css')
def serve_css():
    """Serve CSS file"""
    possible_paths = [
        os.path.join(BASE_DIR, 'styles.css'),
        os.path.join(BASE_DIR, '..', 'styles.css'),
        os.path.join(BASE_DIR, '..', 'HR-ChatBot', 'styles.css'),
        os.path.join(BASE_DIR, 'HR-ChatBot', 'styles.css'),
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return send_file(path)
    
    return "CSS file not found", 404

@app.route('/script.js')
def serve_js():
    """Serve JS file"""
    possible_paths = [
        os.path.join(BASE_DIR, 'script.js'),
        os.path.join(BASE_DIR, '..', 'script.js'),
        os.path.join(BASE_DIR, '..', 'HR-ChatBot', 'script.js'),
        os.path.join(BASE_DIR, 'HR-ChatBot', 'script.js'),
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return send_file(path)
    
    return "JS file not found", 404

@app.route('/api/chat', methods=['POST'])
def chat():
    """Main chat endpoint"""
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        session_id = data.get('session_id', 'default')
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        # Get or create conversation history
        if session_id not in conversation_history:
            conversation_history[session_id] = []
        
        # Add user message to history
        conversation_history[session_id].append({
            'role': 'user',
            'content': user_message,
            'timestamp': get_timestamp()
        })
        
        # Process intent
        intent = intent_handler.classify_intent(user_message)
        
        # Generate response with session_id for tracking
        response, is_resolved = response_generator.generate_response(
            user_message, 
            intent, 
            conversation_history[session_id],
            session_id
        )
        
        # Add bot response to history
        conversation_history[session_id].append({
            'role': 'bot',
            'content': response,
            'timestamp': get_timestamp(),
            'intent': intent,
            'resolved': is_resolved
        })
        
        # Limit history size
        if len(conversation_history[session_id]) > 50:
            conversation_history[session_id] = conversation_history[session_id][-50:]
        
        return jsonify({
            'response': response,
            'intent': intent,
            'session_id': session_id,
            'resolved': is_resolved
        }), 200
        
    except Exception as e:
        logger.error(f"Error processing message: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/reset', methods=['POST'])
def reset_conversation():
    """Reset conversation history for a session"""
    try:
        data = request.json
        session_id = data.get('session_id', 'default')
        
        if session_id in conversation_history:
            conversation_history[session_id] = []
        
        return jsonify({'message': 'Conversation reset successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'hr-chatbot-backend'}), 200

def get_timestamp():
    """Get current timestamp"""
    from datetime import datetime
    return datetime.now().isoformat()

if __name__ == '__main__':
    # Get local IP address
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    
    print("\n" + "=" * 60)
    print("🤖 HR CHATBOT SERVER IS RUNNING")
    print("=" * 60)
    print(f"\n📁 Current directory: {BASE_DIR}")
    print(f"\n📱 Access your chatbot at:")
    print(f"   ➜ Local:   http://127.0.0.1:5000")
    print(f"   ➜ Local:   http://localhost:5000")
    print(f"   ➜ Network: http://{local_ip}:5000")
    
    print("\n📁 File check:")
    # Check where index.html is
    possible_index_paths = [
        os.path.join(BASE_DIR, 'index.html'),
        os.path.join(BASE_DIR, '..', 'index.html'),
        os.path.join(BASE_DIR, '..', 'HR-ChatBot', 'index.html'),
    ]
    
    for path in possible_index_paths:
        if os.path.exists(path):
            print(f"   ✅ Found index.html at: {path}")
    
    print("\n💡 Click on http://127.0.0.1:5000 to open the HR Chatbot")
    print("⚠️  Keep this terminal running")
    print("🔴 Press CTRL+C to stop the server")
    print("=" * 60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
    

# cd C:\Users\hp\Desktop\ngrok
#  .\ngrok http 5000 