"""
HR Agent - Handles payroll, leave requests, HR policies
"""

from .base_agent import BaseAgent
import re
import random

class HRAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="HR Support Agent",
            description="Handles HR-related queries including payroll, leave requests, and HR policies"
        )
        
        self.knowledge_base = {
            'leave_policy': {
                'annual_leave': '21 days per year',
                'sick_leave': '12 days per year',
                'maternity_leave': '26 weeks',
                'paternity_leave': '2 weeks'
            },
            'payroll': {
                'pay_date': 'Last working day of the month',
                'pay_slip': 'Available on employee portal',
                'tax_documents': 'Form 16 available in April'
            },
            'policies': {
                'dress_code': 'Business casual, formal on client meetings',
                'working_hours': '9:00 AM to 6:00 PM',
                'remote_work': 'Hybrid model - 3 days office, 2 days remote'
            }
        }
        
        # Multiple response variations for each type
        self.response_variations = {
            'leave_request': [
                "To apply for leave, please log into the employee portal and submit your leave request at least 2 days in advance. Your manager will need to approve it.",
                "You can request leave through our employee portal - just make sure to submit it at least 48 hours before your planned leave. Manager approval is required.",
                "Leave applications are processed through the employee portal. Submit your request with at least 2 days notice, and your manager will review and approve it.",
                "For leave requests, access the employee portal and fill out the leave application form. Remember to give your manager at least 2 days to review your request."
            ],
            'payroll_query': [
                "For payroll-related queries, you can check your pay slip on the employee portal. If you have specific questions, please contact payroll@company.com",
                "Your pay slip is available on the employee portal. For any payroll concerns or questions, reach out to payroll@company.com",
                "Check the employee portal for your pay slip details. If you need assistance with payroll matters, contact our payroll team at payroll@company.com",
                "You'll find your pay slip on the employee portal. For payroll inquiries or issues, the payroll team at payroll@company.com can help you."
            ],
            'policy_info': [
                "You can find all HR policies in the employee handbook available on the company intranet.",
                "All HR policies are documented in the employee handbook, which you can access through the company intranet.",
                "The employee handbook on our company intranet contains comprehensive HR policy information.",
                "Check the company intranet for the employee handbook - it has all the HR policies you need."
            ],
            'benefits': [
                "Our benefits package includes health insurance, life insurance, provident fund, and flexible working arrangements.",
                "We offer a comprehensive benefits package: health insurance, life insurance, provident fund, plus flexible work options.",
                "Your benefits include health and life insurance, provident fund contributions, and flexible working arrangements.",
                "The company provides health insurance, life insurance, PF benefits, and flexible work policies as part of our benefits package."
            ]
        }
    
    def get_varied_response(self, response_type):
        """Get a random variation of the response"""
        return random.choice(self.response_variations[response_type])
    
    def process_message(self, message: str, context: str) -> str:
        message_lower = message.lower()
        
        # Leave-related queries
        if any(word in message_lower for word in ['leave', 'vacation', 'holiday', 'sick']):
            if 'apply' in message_lower or 'request' in message_lower:
                return self.get_varied_response('leave_request')
            elif 'policy' in message_lower or 'how many' in message_lower:
                policy_variations = [
                    f"Here's our leave policy breakdown: Annual Leave: {self.knowledge_base['leave_policy']['annual_leave']}, Sick Leave: {self.knowledge_base['leave_policy']['sick_leave']}, Maternity Leave: {self.knowledge_base['leave_policy']['maternity_leave']}, Paternity Leave: {self.knowledge_base['leave_policy']['paternity_leave']}",
                    f"Our leave entitlements are: {self.knowledge_base['leave_policy']['annual_leave']} annual leave, {self.knowledge_base['leave_policy']['sick_leave']} sick leave, {self.knowledge_base['leave_policy']['maternity_leave']} maternity leave, and {self.knowledge_base['leave_policy']['paternity_leave']} paternity leave.",
                    f"Leave policy details: You get {self.knowledge_base['leave_policy']['annual_leave']} for annual leave, {self.knowledge_base['leave_policy']['sick_leave']} for sick leave, plus {self.knowledge_base['leave_policy']['maternity_leave']} maternity and {self.knowledge_base['leave_policy']['paternity_leave']} paternity leave."
                ]
                return random.choice(policy_variations)
        
        # Payroll queries
        elif any(word in message_lower for word in ['payroll', 'salary', 'pay slip', 'pay']):
            payroll_variations = [
                f"{self.get_varied_response('payroll_query')} Salaries are processed on the {self.knowledge_base['payroll']['pay_date']}.",
                f"{self.get_varied_response('payroll_query')} We process payroll on the {self.knowledge_base['payroll']['pay_date']}.",
                f"{self.get_varied_response('payroll_query')} Pay day is the {self.knowledge_base['payroll']['pay_date']}."
            ]
            return random.choice(payroll_variations)
        
        # Policy queries
        elif any(word in message_lower for word in ['policy', 'dress code', 'working hours', 'remote work']):
            if 'dress' in message_lower:
                dress_variations = [
                    f"Our dress code policy is: {self.knowledge_base['policies']['dress_code']}",
                    f"Dress code guidelines: {self.knowledge_base['policies']['dress_code']}",
                    f"For dress code, we follow: {self.knowledge_base['policies']['dress_code']}"
                ]
                return random.choice(dress_variations)
            elif 'hours' in message_lower or 'time' in message_lower:
                hours_variations = [
                    f"Our working hours are: {self.knowledge_base['policies']['working_hours']}",
                    f"Standard work timings: {self.knowledge_base['policies']['working_hours']}",
                    f"Office hours are {self.knowledge_base['policies']['working_hours']}"
                ]
                return random.choice(hours_variations)
            elif 'remote' in message_lower or 'work from home' in message_lower:
                remote_variations = [
                    f"Remote work policy: {self.knowledge_base['policies']['remote_work']}",
                    f"Our hybrid work model: {self.knowledge_base['policies']['remote_work']}",
                    f"Work from home policy: {self.knowledge_base['policies']['remote_work']}"
                ]
                return random.choice(remote_variations)
            else:
                return self.get_varied_response('policy_info')
        
        # Benefits queries
        elif any(word in message_lower for word in ['benefits', 'insurance', 'pf', 'provident fund']):
            return self.get_varied_response('benefits')
        
        # Performance/Appraisal
        elif any(word in message_lower for word in ['appraisal', 'performance', 'review']):
            appraisal_variations = [
                "Performance appraisals are conducted annually in March. You'll receive a notification to complete your self-assessment. Please discuss your goals and achievements with your manager.",
                "We conduct annual performance reviews in March. You'll get a notification for self-assessment, and then have a discussion with your manager about goals and achievements.",
                "Annual performance evaluations happen in March. The process includes self-assessment followed by a review meeting with your manager to discuss performance and goals.",
                "Performance review cycle is annual, typically in March. You'll complete a self-evaluation and then meet with your manager to review your achievements and set future goals."
            ]
            return random.choice(appraisal_variations)
        
        # Default HR response
        else:
            default_variations = [
                "I'm here to help with HR-related queries including leave policies, payroll, benefits, and company policies. What specific information do you need?",
                "I can assist you with HR matters like leave requests, payroll questions, benefits information, and company policies. How can I help you today?",
                "I handle HR-related questions about leaves, salary, benefits, and workplace policies. What would you like to know?",
                "I'm your HR support for questions about leave policies, payroll, employee benefits, and company guidelines. What can I help you with?"
            ]
            return random.choice(default_variations)