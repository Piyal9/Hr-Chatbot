# chatbot/knowledge_base.py

class KnowledgeBase:
    def __init__(self):
        self.faqs = {
            'login_issue': {
                'password_reset': """🔐 Forgot your password? Follow these steps:

1. Click 'Forgot Password' on login page
2. Enter your email address / employee ID
3. Check your email for reset link (check spam folder)
4. Create a new password

⚠️ Password requirements:
• Minimum 8 characters
• At least 1 uppercase letter
• At least 1 number

✅ After following these steps, did your issue get resolved?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'account_locked': """🔒 Account Locked - Let's fix this!

Your account may be locked due to multiple failed attempts.

How to unlock:
1. Wait 15 minutes - automatic unlock
2. Use 'Forgot Password' to reset
3. Contact HR for immediate unlock

✅ After trying these steps, did your issue get resolved?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'general': """🔐 Having trouble logging in?

Try these solutions:
• Clear browser cache and cookies
• Use 'Forgot Password' to reset
• Check if Caps Lock is ON
• Try incognito/private mode
• Contact HR if issue persists

✅ After trying these steps, did your issue get resolved?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR"""
            },
            
            'employee_master': {
                'create': """👥 Employee Master - Creation

To create a new employee record:

**Required Information:**
• Employee ID (unique)
• Full Name
• Date of Birth
• Email ID
• Phone Number
• Department
• Designation
• Date of Joining
• Reporting Manager

**Process:**
1. Go to Employee Master module
2. Click 'Add New Employee'
3. Fill all mandatory fields
4. Upload documents (if required)
5. Submit for approval
6. Employee ID generated after approval

**Note:** New employees need onboarding approval before accessing the system.

✅ After following these steps, was the employee created successfully?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'update': """✏️ Employee Master - Update

To update employee information:

**Editable Fields:**
• Contact details
• Emergency contact
• Bank account details
• Address
• Qualification updates
• Skill additions

**Process:**
1. Search for employee by ID or name
2. Click 'Edit' button
3. Make necessary changes
4. Save changes
5. Changes logged in audit trail

**Restricted Fields (require approval):**
• Department transfer
• Designation change
• Reporting manager change
• Salary revision

✅ Was the employee record updated successfully?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'general': """👥 Employee Master Management

**Available Actions:**
• ➕ Create new employee record
• ✏️ Update existing employee details
• 🔍 View employee information
• 📄 Generate employee reports
• 🏷️ Manage employee status (Active/Inactive)

**Quick Tips:**
• Use Employee ID for faster search
• Keep employee data updated
• Document changes for audit purposes

✅ Did this information help you?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR"""
            },
            
            'department': {
                'create': """🏢 Department / Team Creation

To create a new department or team:

**Required Information:**
• Department Name
• Department Code (unique)
• Head of Department
• Parent Department (if any)
• Cost Center Code
• Location

**Process:**
1. Navigate to Organization → Departments
2. Click 'Create Department'
3. Enter department details
4. Assign Department Head
5. Set budget code (if applicable)
6. Submit for approval

**Team Creation within Department:**
1. Select parent department
2. Click 'Add Team'
3. Enter team name and code
4. Assign Team Lead
5. Add team members

✅ Was the department/team created successfully?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'general': """🏢 Department & Team Management

**Department Setup:**
• Create new departments
• Define organizational structure
• Set up reporting hierarchy

**Team Management:**
• Create sub-teams within departments
• Assign team leads
• Manage team members

**Common Issues:**
• Duplicate department codes
• Missing department head assignment
• Budget code conflicts

✅ Did this information help you with department management?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR"""
            },
            
            'shift_timing': {
                'create': """⏰ Shift Timing Setup

To create or modify shift timings:

**Shift Types:**
• 🌅 Day Shift: 9:00 AM - 6:00 PM
• 🌙 Night Shift: 9:00 PM - 6:00 AM
• 🔄 General Shift: 10:00 AM - 7:00 PM
• 📅 Rotational Shift (weekly rotation)

**Setup Process:**
1. Go to Shift Management
2. Click 'Create Shift'
3. Enter shift name (e.g., "Morning Shift")
4. Set start time and end time
5. Define break duration
6. Set grace period (late login tolerance)
7. Assign to departments/employees

**Shift Rules:**
• Minimum gap between shifts: 10 hours
• Overtime calculation based on shift
• Late login tracking with grace period

✅ Was the shift timing set up correctly?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'update': """⏰ Shift Timing Issues - Resolution

**Common Shift Issues & Solutions:**

**Issue: Wrong shift assigned**
→ Solution: Request HR to update shift allocation in employee master

**Issue: Shift timing mismatch**
→ Solution: Check shift master for correct timings, raise request for correction

**Issue: Late login despite being on time**
→ Solution: Check grace period settings, ensure system time is correct

**Issue: Night shift allowance not applied**
→ Solution: Verify shift type is marked as "Night Shift" in master

**To Request Shift Change:**
1. Submit shift change request
2. Get manager approval
3. HR updates shift assignment
4. Effective from next month

✅ Was your shift issue resolved?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'general': """⏰ Shift Timing Management

**Available Shifts:**
• Day Shift (9 AM - 6 PM)
• Night Shift (9 PM - 6 AM)
• General Shift (10 AM - 7 PM)
• Custom Shifts (as defined)

**Features:**
• ✅ Auto attendance mapping
• ✅ Overtime calculation
• ✅ Shift allowance tracking
• ✅ Shift roster management

✅ Did this information help with your shift query?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR"""
            },
            
            'employee_onboarding': {
                'process': """🎯 Employee Onboarding Process

**Step-by-Step Onboarding:**

**1. Pre-onboarding (Before Joining)**
• Document collection
• Background verification
• Offer letter generation
• System account creation

**2. Day 1 - Joining**
• Complete joining form
• Submit original documents for verification
• Receive employee ID and access credentials
• Policy acknowledgement

**3. First Week**
• Induction training
• Team introduction
• System training
• Role-specific training

**4. Approval Workflow**
• HR approval for joining
• Manager approval for onboarding completion
• IT approval for system access
• Facility access approval

**Required Documents:**
• Educational certificates
• Previous employment proof
• ID proof (Aadhar/PAN/Passport)
• Address proof
• Bank account details
• Photographs

✅ Has the onboarding been completed successfully?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'approval': """✅ Employee Onboarding Approval

**Approval Workflow:**

**Pending Approval Status:**
1. 📝 HR Review - Initial document verification
2. 👔 Manager Approval - Role allocation
3. 💻 IT Setup - System access provisioning
4. 🔑 Facility Access - Security clearance

**To Check Approval Status:**
1. Go to Onboarding Dashboard
2. Search by employee name/ID
3. View current approval stage
4. See pending approvers

**Escalation:**
• If stuck > 3 days, contact HR
• Missing documents delay approval
• Manager can expedite approval

**After Full Approval:**
• Employee can access all systems
• Attendance marking enabled
• Leave application available
• Salary processing activated

✅ Was the employee's onboarding approved?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'general': """🎯 Employee Onboarding & Approval

**Onboarding Status:**
• 📋 Pending Documentation
• ✓ Documents Verified
• 👔 Manager Approval Pending
• ✓ Fully Approved
• 🎉 Onboarding Complete

**Common Issues:**
• Missing document submission
• Delayed approval from managers
• System access not granted
• Facility access pending

**Quick Actions:**
• Track onboarding progress
• Upload missing documents
• Request approval reminder

✅ Need more help with onboarding?
• Say "I need help" to speak with HR"""
            },
            
            'leave_management': {
                'opening_balance': """📊 Leave Opening Balance

**Leave Balance Types:**
• 🏖️ Annual Leave (EL) - 12 days/year
• 🤒 Sick Leave (SL) - 12 days/year
• 🎉 Casual Leave (CL) - 6 days/year
• 🎁 Compensatory Off (Comp-off)

**Opening Balance Calculation:**
• New hires: Pro-rated based on joining date
• Existing employees: Previous year carry forward (max 15 days)
• Annual credit: January 1st each year

**To Check Your Balance:**
1. Go to Leave Dashboard
2. View "Leave Balance" section
3. Check each leave type balance
4. See carry forward details

**Leave Lapse Policy:**
• Unused leaves lapse on December 31
• Maximum carry forward: 15 days
• Sick leave cannot be carried forward
• Encashment available for EL only

✅ Was your opening leave balance information helpful?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'application': """📝 Leave Application Process

**How to Apply for Leave:**

**Step 1: Check Available Balance**
• Verify you have sufficient leave balance
• Check blackout periods (if any)

**Step 2: Submit Application**
1. Go to Leave → Apply Leave
2. Select leave type (EL/SL/CL/Comp-off)
3. Select from date and to date
4. Enter reason for leave
5. Add supporting document (for medical leave)
6. Submit application

**Step 3: Approval Workflow**
• Reports to Manager → First level approval
• HR → Second level approval (if required)
• Email notification on status change

**Application Rules:**
• Min 1 day advance notice for CL
• 3+ days advance notice for EL
• Medical leave with doctor's certificate (3+ days)
• Emergency leave - call manager + apply

✅ Did you successfully apply for leave?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'approval': """✓ Leave Approval Process

**For Employees (Applicants):**

**Check Application Status:**
1. Go to Leave → My Applications
2. Status indicators:
   • 🟡 Pending - Awaiting approval
   • 🟢 Approved - Leave granted
   • 🔴 Rejected - Check rejection reason
   • ⚪ Cancelled - Withdrawn by you

**If Rejected:**
• Check reason from approver
• Resubmit with corrections
• Discuss with manager

**For Managers (Approvers):**

**To Approve/Reject:**
1. Go to Leave → Pending Approvals
2. Review employee leave request
3. Check team coverage
4. Approve or Reject with comments
5. System notifies employee

**Approval SLA:**
• Within 24 hours for CL
• Within 48 hours for EL
• Immediate for emergency leave

✅ Was the leave approved/rejected appropriately?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'lapse': """⏰ Leave Lapse Policy

**Annual Leave Lapse Rules:**

**When Leaves Lapse:**
• December 31st - End of calendar year
• Unused CL lapses completely
• Unused EL: Max 15 days carry forward
• Unused SL: No carry forward

**Carry Forward Details:**
• EL balance > 15 days lapses automatically
• Max 15 days can be carried to next year
• Carried forward EL valid until March 31
• No cash encashment for lapsed leaves

**Before Year End:**
✅ Plan your leave before December
✅ Check your current balance
✅ Submit EL encashment request (if eligible)
✅ Use CL before it lapses

**Save Your Leaves:**
• Use "Leave Planner" feature
• Schedule leaves in advance
• Request encashment for excess EL

**Important Dates:**
• Dec 15: Last date for leave application
• Dec 31: Leave lapse date
• Jan 15: Updated balance available

✅ Did this explain the leave lapse policy clearly?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'general': """📋 Leave Management System

**Leave Types Available:**
• 🏖️ Earned Leave (EL) - 12 days/year
• 🤒 Sick Leave (SL) - 12 days/year  
• 🎉 Casual Leave (CL) - 6 days/year
• 🎁 Compensatory Off (Comp-off)

**Key Features:**
• Apply leave online
• Track approval status
• View leave balance
• Check leave history
• Request leave encashment

**Need Help With:**
• Opening balance query
• Applying for leave
• Approval status check
• Leave lapse questions

✅ How can I help with your leave management query?
• Say "I need help" to speak with HR"""
            },
            
            'attendance': {
                'entry': """⏱️ Attendance Entry / Clock In-Out

**How to Mark Attendance:**

**Web Portal:**
1. Login to employee portal
2. Click 'Attendance' module
3. Click 'Clock In' at start of shift
4. Click 'Clock Out' at end of shift
5. System captures timestamp automatically

**Mobile App:**
1. Open HR mobile app
2. Tap 'Mark Attendance'
3. Allow location access (if enabled)
4. Tap 'Punch In' / 'Punch Out'
5. Photo capture (if required)

**Manual Entry (For HR/Admin):**
1. Go to Attendance → Manual Entry
2. Select employee
3. Enter date and time
4. Provide reason for manual entry
5. Submit for approval

**Late Arrival / Early Exit:**
• System marks as Late/Early
• Requires manager approval
• Counts towards attendance score

✅ Was your attendance marked successfully?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'view': """📊 View Attendance Logs

**How to View Your Attendance:**

**Individual View:**
1. Go to Attendance → My Attendance
2. Select month/year
3. View daily attendance status:
   • ✅ Present (P)
   • ❌ Absent (A)
   • ⏰ Late (L)
   • 🌙 Half Day (HD)
   • 🟢 Holiday (H)
   • 📅 Weekly Off (WO)

**Detailed Report:**
• Clock-in time
• Clock-out time  
• Total working hours
• Overtime hours
• Break duration

**For Managers (Team Attendance):**
1. Go to Attendance → Team Attendance
2. Select department/team
3. View team-wide attendance
4. Export report for payroll

**Common Issues:**
• Missing punch - Request manual correction
• Wrong timing - Check shift assignment
• System not recording - Contact IT

✅ Were you able to view the attendance logs?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR""",

                'general': """⏱️ Attendance Management

**Attendance Features:**
• ✅ Daily clock in/out
• 📊 Monthly attendance view
• ⏰ Late arrival tracking
• 🌙 Half day management
• 📅 Holiday calendar
• 📈 Attendance reports

**Policies:**
• Grace period: 15 minutes
• Late beyond 30 min = Half day
• Missing punch requires approval
• 3 late entries = 1 day leave deduction

**Quick Actions:**
• Mark attendance now
• Request correction
• View monthly summary
• Download attendance report

✅ Need help with attendance marking?
• Say "I need help" to speak with HR"""
            },
            
            'salary': {
                'setup': """💰 Salary Setup & Structure

**Salary Components Setup:**

**Earnings:**
• Basic Pay (40-50% of CTC)
• House Rent Allowance (HRA)
• Dearness Allowance (DA)
• Conveyance Allowance
• Medical Allowance
• Special Allowance
• Performance Bonus

**Deductions:**
• Provident Fund (PF) - 12% of Basic
• Employee State Insurance (ESI) - if applicable
• Professional Tax (PT) - as per state
• Income Tax (TDS) - as per declaration
• Loan/Advance recovery
• Meal coupons deduction

**Setup Process:**
1. HR creates salary structure by designation
2. Assign structure to employee
3. Enter variable components (if any)
4. Add bank account details
5. Verify with employee

**Important:**
• Salary revision in April each year
• New joinees - pro-rated salary
• Mid-year revision requires approval

✅ Was your salary set up correctly?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with Finance/HR""",

                'process': """⚙️ Salary Process & Payroll

**Monthly Payroll Process:**

**Timeline:**
• 1st-5th: Attendance finalization
• 6th-10th: Leave balance update  
• 11th-15th: Variable pay entry (bonus/incentives)
• 16th-20th: Payroll calculation
• 21st-25th: Salary approval
• 28th-30th: Salary credited

**Payroll Steps:**
1. Collect attendance data
2. Process leaves (paid/unpaid)
3. Calculate earnings & deductions
4. Apply tax calculations
5. Generate salary statement
6. Send for approval
7. Process bank file
8. Salary credited to bank account

**Important Checks:**
• New joinees - check joining date
• Resigned employees - calculate F&F
• Leave Without Pay (LWP) deduction
• Overtime payment (if applicable)

**Common Issues:**
• Salary delay - Check approval status
• Wrong calculation - Raise with HR
• Missing attendance - Complete marking

✅ Was your salary processed correctly this month?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with Finance""",

                'payslip': """📄 Payslip & Salary Statement

**How to Download Payslip:**

**Monthly Payslip:**
1. Login to employee portal
2. Go to Salary → Payslip
3. Select month/year
4. Click 'Download PDF'
5. Save/print for records

**Payslip Contains:**
• 📅 Month & Year
• 👤 Employee Name & ID
• 💰 Earnings breakup
• 📉 Deductions details
• 🎯 Net Payable amount
• 🏦 Bank account credited

**Salary Certificate:**
• Go to Salary → Certificates
• Select "Salary Certificate"
• Choose period (Last 3/6/12 months)
• Download for visa/bank loan

**Form 16 (Tax Certificate):**
• Available in April-May
• For previous financial year
• Required for ITR filing

**If Payslip Not Available:**
• Month not yet processed
• Employee not confirmed
• System access issue
• Contact HR for assistance

✅ Were you able to download your payslip?
• Say "Yes" or "Resolved" if it worked
• Say "I need help" to speak with HR/Finance""",

                'general': """💰 Salary & Payroll Management

**Salary Features:**
• 📊 Salary structure setup
• 💰 Monthly payroll processing
• 📄 Digital payslip download
• 📈 Tax calculation (TDS)
• 🏦 Bank file generation
• 📋 Form 16 issuance

**Quick Access:**
• View salary breakup
• Download payslip
• Check tax deductions
• Request salary certificate

**Important Contacts:**
• Salary discrepancy: Payroll Team
• Tax-related: Finance Team
• Attendance issues: HR Team

✅ How can I help with your salary query?
• Say "I need help" to speak with HR/Finance"""
            }
        }
        
        self.solutions = {
            'employee_master': self.faqs['employee_master']['general'],
            'department': self.faqs['department']['general'],
            'shift_timing': self.faqs['shift_timing']['general'],
            'employee_onboarding': self.faqs['employee_onboarding']['general'],
            'leave_management': self.faqs['leave_management']['general'],
            'attendance': self.faqs['attendance']['general'],
            'salary': self.faqs['salary']['general']
        }
        
        # Contact information - HR/Support contact
        self.contact_info = """📞 **HR Support Contact Information:**

**HR Helpline:**
• **Phone:** +1-800-123-4567 (9 AM - 6 PM, Mon-Fri)
• **Email:** hr@superinfolabs.com
• **HR Portal:** hr.example.com

**Payroll/Finance:**
• **Email:** payroll@superinfolabs.com
• **Phone:** +1-800-123-4568 (10 AM - 5 PM)

**IT Support:**
• **Email:** it-support@superinfolabs.com
• **Phone:** +1-800-123-4569 (24/7 for system issues)

**Response Times:**
• HR Queries: Within 4 business hours
• Payroll Queries: Within 24 hours
• IT Support: Immediate during work hours

Please have your Employee ID ready for faster assistance.

💡 Type "reset" to start new conversation or "menu" to see options."""

        self.escalation_responses = {
            'unresolved': """I apologize that I couldn't resolve your issue. 

Here's how to reach our HR support team:

📞 **HR Helpline:** +1-800-123-4567 (9 AM - 6 PM)
📧 **Email:** hr@superinfolabs.com
💬 **HR Chat:** hr.example.com/chat

Please reference your Employee ID: {session_id}

Our HR team will prioritize your issue!""",

            'complex_issue': """This seems complex and needs HR assistance.

Contact our HR support team:

📞 **Priority HR Support:** +1-800-123-4567
📧 **Email:** hr@superinfolabs.com
💬 **Live HR Agent:** hr.example.com/chat

Average response time: Under 2 hours during business hours""",

            'payroll_escalation': """For payroll/salary issues:

📞 **Payroll Support:** +1-800-123-4568
📧 **Email:** payroll@superinfolabs.com
💬 **Live Chat:** payroll.example.com/help

Please have ready:
• Employee ID
• Month of issue
• Specific salary component query"""
        }
    
    def get_response(self, intent: str, sub_category: str = 'general') -> str:
        """Get response from knowledge base"""
        if intent in self.faqs:
            if sub_category in self.faqs[intent]:
                return self.faqs[intent][sub_category]
            return self.faqs[intent].get('general', self._default_response(intent))
        elif intent in self.solutions:
            return self.solutions[intent]
        return self._default_response(intent)
    
    def get_contact_info(self) -> str:
        """Get contact information - only called when user asks for help"""
        return self.contact_info
    
    def get_escalation_response(self, response_type: str = 'unresolved', session_id: str = None) -> str:
        """Get escalation message with contact information"""
        response = self.escalation_responses.get(response_type, self.escalation_responses['unresolved'])
        if session_id:
            response = response.replace('{session_id}', session_id[:8])
        return response
    
    def get_followup_question(self) -> str:
        """Get follow-up question after providing solution"""
        return "\n\n✅ After trying these steps, did your issue get resolved?\n• Say 'Yes' or 'Resolved' if it worked\n• Say 'I need help' to speak with HR"
    
    def _default_response(self, intent: str) -> str:
        """Return default response for unknown intent"""
        responses = {
            'greeting': """Hello! 👋 Welcome to HR Support Portal. How can I help you today?

I can assist with:
• 🔐 Login & Account access
• 👥 Employee Master (Create/Update)
• 🏢 Department & Team Creation
• ⏰ Shift Timing Management
• 🎯 Employee Onboarding & Approval
• 📋 Leave Management (Apply/Approve/Lapse)
• ⏱️ Attendance Logs & Tracking
• 💰 Salary Setup, Process & Payslip

Just describe your issue and I'll do my best to help!

💡 For immediate HR assistance, just say "I need help" """,

            'farewell': "Thank you for using HR Support! Have a great day! 👋",

            'thanks': "You're welcome! 😊 Is there anything else I can help with?",

            'general_query': """I understand you need HR assistance. Could you provide more details?

I can help with:
• Employee Master (Create/Update employee records) 👥
• Department & Team Creation 🏢
• Shift Timing & Schedules ⏰
• Onboarding & Approval Process 🎯
• Leave Applications & Balance 📋
• Attendance Marking & Logs ⏱️
• Salary & Payslip Queries 💰

Just tell me what you need help with.

💡 Need to speak with HR? Just say "I need help" """
        }
        return responses.get(intent, "I'm here to help with HR queries! Please tell me more about your issue.\n\n💡 Need HR assistance? Just say 'I need help'")