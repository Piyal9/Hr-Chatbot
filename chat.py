import requests
import uuid

print("=" * 60)
print("🤖 HR Support Chatbot")
print("=" * 60)
print("Commands: 'quit' to exit | 'reset' to clear | 'menu' to show options")
print("=" * 60)

session_id = str(uuid.uuid4())[:8]
show_menu = True

while True:
    if show_menu:
        print("\n" + "=" * 50)
        print("📋 Choose an option (or type your question):")
        print("=" * 50)
        print("  1. 🔐 Login & Account Issues")
        print("  2. 👥 Employee Master (Create/Update)")
        print("  3. 🏢 Department & Team Creation")
        print("  4. ⏰ Shift Timing Issues")
        print("  5. 🎯 Employee Onboarding & Approval")
        print("  6. 📋 Leave Management")
        print("  7. ⏱️ Attendance Logs")
        print("  8. 💰 Salary & Payslip")
        print("  9. ❓ Other HR Questions")
        print("=" * 50)
        show_menu = False
    
    user_input = input("\n👤 You: ").strip()
    
    if user_input.lower() == 'quit':
        print("🤖 Bot: Thank you for using HR Support! Have a great day! 👋")
        break
    elif user_input.lower() == 'reset':
        requests.post("http://127.0.0.1:5000/api/reset", 
                     json={"session_id": session_id})
        print("🤖 Bot: Conversation reset! Starting fresh.")
        show_menu = True
        continue
    elif user_input.lower() == 'menu':
        show_menu = True
        continue
    
    # Map number choices
    if user_input == '1':
        message = "I cannot login to my account"
        print(f"👤 You selected: Login Issues")
    elif user_input == '2':
        message = "How to create a new employee record?"
        print(f"👤 You selected: Employee Master")
    elif user_input == '3':
        message = "How to create a new department or team?"
        print(f"👤 You selected: Team Creation")
    elif user_input == '4':
        message = "I have an issue with shift timing"
        print(f"👤 You selected: Shift Timing Issues")
    elif user_input == '5':
        message = "What is the employee onboarding process?"
        print(f"👤 You selected: Onboarding & Approval")
    elif user_input == '6':
        message = "I need help with leave application"
        print(f"👤 You selected: Leave Management")
    elif user_input == '7':
        message = "How to view attendance logs?"
        print(f"👤 You selected: Attendance Logs")
    elif user_input == '8':
        message = "How to download my payslip?"
        print(f"👤 You selected: Salary & Payslip")
    elif user_input == '9':
        message = "I need help with something else"
        print(f"👤 You selected: Other HR Questions")
    else:
        message = user_input
    
    try:
        response = requests.post("http://127.0.0.1:5000/api/chat",
                                json={"message": message, "session_id": session_id})
        
        if response.status_code == 200:
            data = response.json()
            print(f"\n🤖 Bot: {data['response']}")
            
            print("\n" + "-" * 40)
            print("💡 Type 'menu' for options or continue typing your question")
        else:
            print("🤖 Bot: Sorry, I'm having trouble right now.")
    except Exception as e:
        print("🤖 Bot: Error connecting to server. Make sure the server is running.")



'''
# Step 1: Check current location (you'll see Next_GEN)
pwd

# Step 2: Change to chatbot-backend folder
cd chatbot-backend

# Step 3: Verify you're in the right place (you should see app.py and chat.py)
dir *.py

# Step 4: Activate virtual environment
venv\Scripts\activate

# Step 5: Run the chatbot
python chat.py


'''