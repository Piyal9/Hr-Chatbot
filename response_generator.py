from .intent_handler import IntentHandler
from .knowledge_base import KnowledgeBase
from typing import List, Dict

class ResponseGenerator:
    def __init__(self):
        self.intent_handler = IntentHandler()
        self.knowledge_base = KnowledgeBase()
        self.failed_attempts = {}
        self.resolution_status = {}
        
    def generate_response(self, user_message: str, intent: str, history: List[Dict], session_id: str = None) -> tuple:
        """Generate appropriate response based on intent and context.
        Returns tuple: (response_text, is_resolved)"""
        
        # Extract entities
        entities = self.intent_handler.extract_entities(user_message)
        
        # Initialize tracking for new session
        if session_id and session_id not in self.resolution_status:
            self.resolution_status[session_id] = False
        
        if session_id and session_id not in self.failed_attempts:
            self.failed_attempts[session_id] = 0
        
        # Handle NEED HELP intent - DIRECT CONTACT INFO, NO EXTRA TEXT
        if intent == 'need_help':
            contact_info = self.knowledge_base.get_contact_info()
            return contact_info, False
        
        # Handle special intents
        if intent == 'greeting':
            return self._greeting_response(history), False
        elif intent == 'farewell':
            return "Thank you for contacting HR Support! Feel free to come back if you need further assistance. Have a great day! 👋", True
        elif intent == 'thanks':
            self.resolution_status[session_id] = True
            return "You're very welcome! 😊 I'm glad I could help. Is there anything else I can assist with?", True
        
        # Get response from knowledge base with specific handling
        response = self._get_contextual_response(intent, user_message, entities)
        
        # Check if user is confirming resolution
        confirming_resolution = any(phrase in user_message.lower() for phrase in [
            'resolved', 'solved', 'fixed', 'worked', 'got it', 'yes'
        ])
        
        if confirming_resolution:
            self.resolution_status[session_id] = True
            return response + "\n\n✅ Glad to hear your issue is resolved!", True
        
        return response, False
    
    def _greeting_response(self, history: List[Dict]) -> str:
        """Generate personalized greeting"""
        if len(history) == 0:
            return """Hello! 👋 Welcome to HR Support Portal.

I can help you with:
• 🔐 Login & Account access
• 👥 Employee Master (Create/Update)
• 🏢 Department & Team Creation
• ⏰ Shift Timing Management
• 🎯 Employee Onboarding & Approval
• 📋 Leave Management (Apply/Approve/Lapse)
• ⏱️ Attendance Logs & Tracking
• 💰 Salary Setup, Process & Payslip

What HR issue can I help you with today?

💡 Need human assistance? Just say "I need help" """
        else:
            return "Welcome back! How can I assist you further?\n\n💡 Need HR assistance? Just say 'I need help'"
    
    def _get_contextual_response(self, intent: str, message: str, entities: Dict) -> str:
        """Get response based on context"""
        
        message_lower = message.lower()
        
        # Login issues
        if intent == 'login_issue':
            if 'password' in message_lower or 'reset' in message_lower:
                return self.knowledge_base.get_response('login_issue', 'password_reset')
            elif 'locked' in message_lower or 'blocked' in message_lower:
                return self.knowledge_base.get_response('login_issue', 'account_locked')
            else:
                return self.knowledge_base.get_response('login_issue')
        
        # Employee Master issues
        elif intent == 'employee_master':
            if 'create' in message_lower or 'add' in message_lower or 'new' in message_lower:
                return self.knowledge_base.get_response('employee_master', 'create')
            elif 'update' in message_lower or 'edit' in message_lower or 'change' in message_lower:
                return self.knowledge_base.get_response('employee_master', 'update')
            else:
                return self.knowledge_base.get_response('employee_master')
        
        # Department/Team creation
        elif intent == 'department':
            if 'create' in message_lower or 'new' in message_lower or 'add' in message_lower:
                return self.knowledge_base.get_response('department', 'create')
            else:
                return self.knowledge_base.get_response('department')
        
        # Shift timing issues
        elif intent == 'shift_timing':
            if 'create' in message_lower or 'setup' in message_lower or 'new' in message_lower:
                return self.knowledge_base.get_response('shift_timing', 'create')
            elif 'issue' in message_lower or 'wrong' in message_lower or 'problem' in message_lower:
                return self.knowledge_base.get_response('shift_timing', 'update')
            else:
                return self.knowledge_base.get_response('shift_timing')
        
        # Employee onboarding
        elif intent == 'employee_onboarding':
            if 'process' in message_lower or 'how to' in message_lower:
                return self.knowledge_base.get_response('employee_onboarding', 'process')
            elif 'approval' in message_lower or 'status' in message_lower or 'pending' in message_lower:
                return self.knowledge_base.get_response('employee_onboarding', 'approval')
            else:
                return self.knowledge_base.get_response('employee_onboarding')
        
        # Leave management
        elif intent == 'leave_management':
            if 'opening' in message_lower or 'balance' in message_lower:
                return self.knowledge_base.get_response('leave_management', 'opening_balance')
            elif 'apply' in message_lower or 'application' in message_lower or 'request' in message_lower:
                return self.knowledge_base.get_response('leave_management', 'application')
            elif 'approve' in message_lower or 'approved' in message_lower or 'reject' in message_lower:
                return self.knowledge_base.get_response('leave_management', 'approval')
            elif 'lapse' in message_lower or 'expiry' in message_lower or 'expire' in message_lower:
                return self.knowledge_base.get_response('leave_management', 'lapse')
            else:
                return self.knowledge_base.get_response('leave_management')
        
        # Attendance
        elif intent == 'attendance':
            if 'entry' in message_lower or 'mark' in message_lower or 'clock' in message_lower or 'punch' in message_lower:
                return self.knowledge_base.get_response('attendance', 'entry')
            elif 'view' in message_lower or 'log' in message_lower or 'see' in message_lower or 'check' in message_lower:
                return self.knowledge_base.get_response('attendance', 'view')
            else:
                return self.knowledge_base.get_response('attendance')
        
        # Salary
        elif intent == 'salary':
            if 'setup' in message_lower or 'structure' in message_lower:
                return self.knowledge_base.get_response('salary', 'setup')
            elif 'process' in message_lower or 'payroll' in message_lower:
                return self.knowledge_base.get_response('salary', 'process')
            elif 'payslip' in message_lower or 'slip' in message_lower or 'download' in message_lower:
                return self.knowledge_base.get_response('salary', 'payslip')
            else:
                return self.knowledge_base.get_response('salary')
        
        # Default
        else:
            return self.knowledge_base.get_response(intent)