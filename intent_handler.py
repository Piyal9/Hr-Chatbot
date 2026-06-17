# chatbot/intent_handler.py

import re
from typing import Dict, List, Tuple

class IntentHandler:
    def __init__(self):
        self.intent_patterns = {
            'login_issue': [
                r'can\'t login', r'cannot login', r'unable to login', r'login problem',
                r'forgot password', r'reset password', r'account locked', r'account lock',
                r'login failed', r'sign in issue', r'cannot access account',
                r'wont login', r'won\'t login', r'login issue', r'logging in',
                r'password reset', r'forgot my password', r'reset my password',
                r'can\'t sign in', r'cannot sign in'
            ],
            'employee_master': [
                r'employee master', r'create employee', r'add employee', r'new employee',
                r'update employee', r'edit employee', r'employee record', r'employee details',
                r'employee information', r'master data', r'employee profile',
                r'register employee', r'onboard employee', r'employee creation'
            ],
            'department': [
                r'department', r'team creation', r'create department', r'add department',
                r'department management', r'org structure', r'organizational unit',
                r'department head', r'team', r'create team', r'new team', r'team setup'
            ],
            'shift_timing': [
                r'shift', r'shift timing', r'work schedule', r'rotation', r'shift hours',
                r'night shift', r'day shift', r'shift management', r'roster',
                r'timing issue', r'schedule change', r'shift allocation'
            ],
            'employee_onboarding': [
                r'onboarding', r'new hire', r'joining', r'induction', r'welcome',
                r'approval', r'onboard approval', r'hire approval', r'candidate approval',
                r'joining process', r'employee approval', r'hr approval'
            ],
            'leave_management': [
                r'leave', r'leave application', r'apply leave', r'leave request',
                r'leave approval', r'leave balance', r'leave lapse', r'leave expiry',
                r'leave opening', r'opening balance', r'annual leave', r'sick leave',
                r'casual leave', r'leave policy', r'pending leave', r'leave status'
            ],
            'attendance': [
                r'attendance', r'clock in', r'clock out', r'check in', r'check out',
                r'attendance log', r'view attendance', r'attendance record',
                r'mark attendance', r'late coming', r'early exit', r'attendance entry',
                r'punch in', r'punch out', r'time log', r'daily attendance'
            ],
            'salary': [
                r'salary', r'salary setup', r'compensation', r'payroll', r'payslip',
                r'salary process', r'run payroll', r'salary calculation', r'ctc',
                r'basic pay', r'allowance', r'deduction', r'net salary', r'pay slip',
                r'salary slip', r'wage', r'remuneration', r'pay structure'
            ],
            'need_help': [
                r'need help', r'need assistance', r'talk to human', r'talk to agent',
                r'speak to human', r'speak to agent', r'human support', r'live agent',
                r'connect me to', r'transfer me to', r'real person', r'human assistance',
                r'customer service', r'support team', r'contact support', r'reach support',
                r'hr help', r'speak to hr'
            ],
            'greeting': [
                r'^hello$', r'^hi$', r'^hey$', r'^greetings$', r'good morning',
                r'good afternoon', r'good evening', r'^hey there$', r'^hi there$',
                r'^hello there$'
            ],
            'farewell': [
                r'bye', r'goodbye', r'see you', r'take care', r'thanks bye',
                r'^bye$', r'^exit$', r'^quit$'
            ],
            'thanks': [
                r'thank', r'thanks', r'appreciate', r'grateful', r'thank you',
                r'thx', r'ty'
            ]
        }
    
    def classify_intent(self, message: str) -> str:
        """Classify the intent of user message"""
        message_lower = message.lower().strip()
        
        # Check each intent pattern
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, message_lower, re.IGNORECASE):
                    print(f"DEBUG: Matched intent '{intent}' with pattern '{pattern}'")
                    return intent
        
        print(f"DEBUG: No intent matched, defaulting to general_query")
        return 'general_query'
    
    def extract_entities(self, message: str) -> Dict[str, str]:
        """Extract relevant entities from message"""
        entities = {}
        
        # Extract employee ID / code
        emp_patterns = [
            r'emp[_\s]*([A-Z0-9]{3,})',
            r'employee[#\s]*([A-Z0-9]{3,})',
            r'EMP([A-Z0-9]{3,})'
        ]
        
        for pattern in emp_patterns:
            emp_match = re.search(pattern, message, re.IGNORECASE)
            if emp_match:
                entities['employee_id'] = emp_match.group(1)
                break
        
        # Extract department name
        dept_match = re.search(r'(?:department|dept)\s+(\w+)', message, re.IGNORECASE)
        if dept_match:
            entities['department'] = dept_match.group(1)
        
        # Extract leave type
        leave_types = ['annual', 'sick', 'casual', 'earned', 'comp-off']
        for lt in leave_types:
            if lt in message.lower():
                entities['leave_type'] = lt
                break
        
        # Extract date
        date_match = re.search(r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})', message)
        if date_match:
            entities['date'] = date_match.group(1)
        
        # Extract shift name
        shift_match = re.search(r'(?:shift|roster)\s+(\w+)', message, re.IGNORECASE)
        if shift_match:
            entities['shift'] = shift_match.group(1)
        
        return entities