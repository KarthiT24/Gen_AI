"""
Onboarding Agent - Handles new hire setup, orientation, onboarding process
"""

from .base_agent import BaseAgent
import random

class OnboardingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Onboarding Support Agent",
            description="Handles new hire onboarding, orientation, and setup processes"
        )
        
        self.knowledge_base = {
            'pre_joining': {
                'documents': 'Offer letter, ID proofs, Educational certificates, Previous employment documents',
                'medical': 'Medical checkup at designated centers',
                'background_check': 'Background verification process - 7-10 days',
                'contact': 'onboarding@company.com for pre-joining queries'
            },
            'first_day': {
                'reporting_time': '10:00 AM at Reception, Main Building',
                'documents_to_bring': 'Original documents for verification, Passport size photos',
                'contact_person': 'HR Representative will meet you at reception',
                'dress_code': 'Business casual for first day'
            },
            'setup_process': {
                'id_card': 'Photo capture and ID card creation - Same day',
                'laptop_allocation': 'IT will provide laptop and accessories',
                'email_account': 'Email and system accounts created within 2 hours',
                'access_cards': 'Building and floor access cards provided'
            },
            'orientation': {
                'duration': '3 days comprehensive orientation program',
                'schedule': 'Day 1: Company overview, Day 2: Department introduction, Day 3: Role-specific training',
                'buddy_system': 'Assigned buddy for first 30 days',
                'mandatory_training': 'Information Security, Code of Conduct, Safety training'
            },
            'contacts': {
                'onboarding_team': 'onboarding@company.com',
                'hr_helpdesk': '+91-XXXX-XXXX-XX',
                'it_setup': 'itsetup@company.com',
                'buddy_coordinator': 'buddy@company.com'
            }
        }
        
        # Multiple response variations for each type
        self.response_variations = {
            'pre_joining_help': [
                "I'll help you with pre-joining requirements and preparation for your first day.",
                "Let me assist you with pre-joining formalities and first day preparation.",
                "I can guide you through pre-joining requirements and help you prepare for joining.",
                "I'll support you with pre-joining processes and first day readiness."
            ],
            'first_day_guidance': [
                "Let me guide you through what to expect and prepare for your first day.",
                "I'll walk you through first day expectations and preparation steps.",
                "Let me help you understand what to expect and how to prepare for your first day.",
                "I can guide you through first day procedures and preparation requirements."
            ],
            'setup_assistance': [
                "I can help you understand the setup process for your accounts, equipment, and access.",
                "Let me explain the setup procedures for accounts, equipment, and access systems.",
                "I'll guide you through the setup process for your work accounts, equipment, and access.",
                "I can assist you with understanding account setup, equipment allocation, and access procedures."
            ]
        }
    
    def get_varied_response(self, response_type):
        """Get a random variation of the response"""
        return random.choice(self.response_variations[response_type])
    
    def process_message(self, message: str, context: str) -> str:
        message_lower = message.lower()
        
        # Pre-joining queries
        if any(word in message_lower for word in ['pre-joining', 'before joining', 'documents required', 'medical']):
            if 'documents' in message_lower:
                return f"Pre-joining Documents Required: {self.knowledge_base['pre_joining']['documents']}. Submit copies to: {self.knowledge_base['pre_joining']['contact']}"
            elif 'medical' in message_lower:
                return f"Medical Requirements: {self.knowledge_base['pre_joining']['medical']}. List of centers will be shared via email."
            elif 'background' in message_lower or 'verification' in message_lower:
                return f"Background Verification: {self.knowledge_base['pre_joining']['background_check']}. HR will coordinate this process."
            else:
                return f"Pre-joining Process: Submit required documents, complete medical checkup, and background verification. Contact: {self.knowledge_base['pre_joining']['contact']}"
        
        # First day queries
        elif any(word in message_lower for word in ['first day', 'joining day', 'reporting', 'where to report']):
            if 'time' in message_lower or 'when' in message_lower:
                return f"First Day Reporting: {self.knowledge_base['first_day']['reporting_time']}. {self.knowledge_base['first_day']['contact_person']}"
            elif 'documents' in message_lower or 'bring' in message_lower:
                documents_variations = [
                    f"Documents to Bring: {self.knowledge_base['first_day']['documents_to_bring']}",
                    f"First day documents needed: {self.knowledge_base['first_day']['documents_to_bring']}",
                    f"Please bring: {self.knowledge_base['first_day']['documents_to_bring']}",
                    f"Required documents for first day: {self.knowledge_base['first_day']['documents_to_bring']}"
                ]
                return random.choice(documents_variations)
            elif 'dress' in message_lower or 'attire' in message_lower:
                return f"First Day Dress Code: {self.knowledge_base['first_day']['dress_code']}"
            else:
                return f"First Day Details: Report at {self.knowledge_base['first_day']['reporting_time']}. Bring: {self.knowledge_base['first_day']['documents_to_bring']}. {self.knowledge_base['first_day']['contact_person']}"
        
        # Setup and account creation
        elif any(word in message_lower for word in ['setup', 'account', 'laptop', 'email', 'id card', 'access card']):
            if 'laptop' in message_lower or 'computer' in message_lower:
                return f"Laptop Setup: {self.knowledge_base['setup_process']['laptop_allocation']}. IT team will configure your system on first day."
            elif 'email' in message_lower or 'account' in message_lower:
                return f"Email Account: {self.knowledge_base['setup_process']['email_account']}. You'll receive login credentials from IT."
            elif 'id card' in message_lower:
                return f"ID Card: {self.knowledge_base['setup_process']['id_card']}. Photo will be taken during onboarding."
            elif 'access' in message_lower:
                return f"Access Cards: {self.knowledge_base['setup_process']['access_cards']}. Security team will provide these."
            else:
                return "Setup Process includes: ID card creation, laptop allocation, email account setup, and access card provision. All completed on first day."
        
        # Orientation program
        elif any(word in message_lower for word in ['orientation', 'induction', 'training', 'program']):
            if 'duration' in message_lower or 'how long' in message_lower:
                return f"Orientation Duration: {self.knowledge_base['orientation']['duration']}. Schedule: {self.knowledge_base['orientation']['schedule']}"
            elif 'buddy' in message_lower:
                return f"Buddy System: {self.knowledge_base['orientation']['buddy_system']}. Contact: {self.knowledge_base['contacts']['buddy_coordinator']}"
            elif 'mandatory' in message_lower or 'required' in message_lower:
                return f"Mandatory Training: {self.knowledge_base['orientation']['mandatory_training']}. Must be completed within first week."
            else:
                return f"Orientation Program: {self.knowledge_base['orientation']['duration']}. {self.knowledge_base['orientation']['schedule']}"
        
        # New hire general queries
        elif any(word in message_lower for word in ['new hire', 'new employee', 'joining process', 'onboarding']):
            return f"Onboarding Process Overview: Pre-joining (documents, medical), First Day (reporting, setup), Orientation ({self.knowledge_base['orientation']['duration']}). Contact: {self.knowledge_base['contacts']['onboarding_team']}"
        
        # Contact information
        elif any(word in message_lower for word in ['contact', 'help', 'support', 'phone']):
            return f"Onboarding Support Contacts: Main: {self.knowledge_base['contacts']['onboarding_team']}, HR: {self.knowledge_base['contacts']['hr_helpdesk']}, IT Setup: {self.knowledge_base['contacts']['it_setup']}"
        
        # Default onboarding response
        else:
            return "I can help you with the complete onboarding process including pre-joining requirements, first day preparation, account setup, and orientation program. What specific information do you need about joining the company?"