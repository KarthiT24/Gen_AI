"""
Academy Agent - Handles training programs, certifications, learning
"""

from .base_agent import BaseAgent
import random

class AcademyAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Academy Support Agent",
            description="Handles training programs, certifications, and learning & development queries"
        )
        
        self.knowledge_base = {
            'training_programs': {
                'technical': 'Cloud Computing, Data Science, AI/ML, Cybersecurity, DevOps',
                'soft_skills': 'Leadership, Communication, Project Management, Time Management',
                'compliance': 'Information Security, Data Privacy, Code of Conduct',
                'domain_specific': 'Industry-specific training based on project requirements'
            },
            'certifications': {
                'cloud': 'AWS, Azure, GCP certifications - Company sponsored',
                'project_management': 'PMP, Agile, Scrum Master certifications',
                'technical': 'Programming languages, frameworks, tools certifications',
                'process': 'Submit certification request with business justification'
            },
            'learning_platforms': {
                'internal': 'Company Learning Portal - learning.company.com',
                'external': 'Coursera, Udemy, Pluralsight partnerships',
                'virtual_classroom': 'Live instructor-led training sessions',
                'self_paced': 'Online modules and video tutorials'
            },
            'contacts': {
                'academy_team': 'academy@company.com',
                'learning_portal': 'learning.company.com',
                'phone': '+91-XXXX-XXXX-XX'
            }
        }
        
        # Multiple response variations for each type
        self.response_variations = {
            'training_inquiry': [
                "I can help you find the right training program based on your role and career goals.",
                "Let me assist you in identifying suitable training programs for your role and objectives.",
                "I'll help you discover training programs that align with your career path and goals.",
                "I can guide you to the most appropriate training programs for your position and aspirations."
            ],
            'certification_help': [
                "For certifications, we offer company-sponsored programs. Let me guide you through the process.",
                "We provide company-sponsored certification programs. I'll walk you through the process.",
                "Our company sponsors various certifications. Let me explain how the process works.",
                "Company-sponsored certifications are available. I can help you understand the process."
            ],
            'learning_path': [
                "We have structured learning paths for different roles and skill levels. I can recommend the best path for you.",
                "Our structured learning paths cater to various roles and skill levels. I'll recommend the right one for you.",
                "We offer organized learning paths for different positions and abilities. Let me suggest the best fit.",
                "Structured learning paths are available for various roles and skills. I can help you choose the right one."
            ]
        }
    
    def get_varied_response(self, response_type):
        """Get a random variation of the response"""
        return random.choice(self.response_variations[response_type])
    
    def process_message(self, message: str, context: str) -> str:
        message_lower = message.lower()
        
        # Training programs
        if any(word in message_lower for word in ['training', 'course', 'program', 'workshop']):
            if any(word in message_lower for word in ['technical', 'programming', 'coding', 'cloud', 'data science', 'python', 'java', 'javascript']):
                return f"Technical Training Available: {self.knowledge_base['training_programs']['technical']}. Access through: {self.knowledge_base['contacts']['learning_portal']}"
            elif any(word in message_lower for word in ['leadership', 'management', 'communication', 'soft skills']):
                return f"Soft Skills Training: {self.knowledge_base['training_programs']['soft_skills']}. These are available as virtual classrooms and self-paced modules."
            elif any(word in message_lower for word in ['compliance', 'security', 'privacy']):
                return f"Compliance Training: {self.knowledge_base['training_programs']['compliance']}. These are mandatory annual trainings available on the learning portal."
            elif 'available' in message_lower or 'list' in message_lower:
                training_list_variations = [
                    f"Training Categories: Technical: {self.knowledge_base['training_programs']['technical']}, Soft Skills: {self.knowledge_base['training_programs']['soft_skills']}, Compliance: {self.knowledge_base['training_programs']['compliance']}",
                    f"Available Training Programs: Technical courses include {self.knowledge_base['training_programs']['technical']}, Soft Skills cover {self.knowledge_base['training_programs']['soft_skills']}, and Compliance training includes {self.knowledge_base['training_programs']['compliance']}",
                    f"Our training offerings: Technical - {self.knowledge_base['training_programs']['technical']}, Soft Skills - {self.knowledge_base['training_programs']['soft_skills']}, Compliance - {self.knowledge_base['training_programs']['compliance']}",
                    f"Training program categories: We have Technical training ({self.knowledge_base['training_programs']['technical']}), Soft Skills development ({self.knowledge_base['training_programs']['soft_skills']}), and Compliance courses ({self.knowledge_base['training_programs']['compliance']})"
                ]
                return random.choice(training_list_variations)
            else:
                return f"Training Programs: We offer technical, soft skills, and compliance training. Visit: {self.knowledge_base['contacts']['learning_portal']} for available courses."
        
        # Certifications
        elif any(word in message_lower for word in ['certification', 'certified', 'exam', 'certificate']):
            if any(word in message_lower for word in ['cloud', 'aws', 'azure', 'gcp']):
                return f"Cloud Certifications: {self.knowledge_base['certifications']['cloud']}. Submit request through learning portal with manager approval."
            elif any(word in message_lower for word in ['project management', 'pmp', 'agile', 'scrum']):
                return f"Project Management Certifications: {self.knowledge_base['certifications']['project_management']}. Company provides training and exam vouchers."
            elif any(word in message_lower for word in ['python', 'java', 'javascript', 'programming', 'technical']):
                return f"Technical Certifications: {self.knowledge_base['certifications']['technical']}. Submit request with business justification through learning portal."
            elif 'process' in message_lower or 'how to' in message_lower:
                return f"Certification Process: {self.knowledge_base['certifications']['process']}. Contact academy team: {self.knowledge_base['contacts']['academy_team']}"
            else:
                return "We offer company-sponsored certifications in Cloud, Project Management, and Technical domains. What specific certification are you interested in?"
        
        # Learning platforms and resources
        elif any(word in message_lower for word in ['learning', 'platform', 'portal', 'coursera', 'udemy']):
            if 'portal' in message_lower or 'platform' in message_lower:
                return f"Learning Platforms: Internal Portal: {self.knowledge_base['learning_platforms']['internal']}, External: {self.knowledge_base['learning_platforms']['external']}"
            elif 'access' in message_lower:
                return f"Access learning resources at: {self.knowledge_base['contacts']['learning_portal']}. Use your company credentials to log in."
        
        # Skill development
        elif any(word in message_lower for word in ['skill', 'development', 'upskill', 'reskill']):
            return f"Skill Development Options: {self.knowledge_base['learning_platforms']['virtual_classroom']}, {self.knowledge_base['learning_platforms']['self_paced']}. Visit: {self.knowledge_base['contacts']['learning_portal']}"
        
        # Learning path recommendations
        elif any(word in message_lower for word in ['path', 'roadmap', 'curriculum', 'recommend']):
            return f"Learning Paths: We have structured curricula for different roles. Contact academy team for personalized recommendations: {self.knowledge_base['contacts']['academy_team']}"
        
        # Schedule and enrollment
        elif any(word in message_lower for word in ['schedule', 'enroll', 'register', 'join']):
            return f"To enroll in training: Visit {self.knowledge_base['contacts']['learning_portal']}, browse available programs, and register. For instructor-led sessions, check the training calendar."
        
        # Contact information
        elif any(word in message_lower for word in ['contact', 'support', 'help']):
            return f"Academy Support: Email: {self.knowledge_base['contacts']['academy_team']}, Portal: {self.knowledge_base['contacts']['learning_portal']}, Phone: {self.knowledge_base['contacts']['phone']}"
        
        # Default academy response
        else:
            return "I can help you with training programs, certifications, learning paths, and skill development opportunities. We offer technical training, soft skills development, and compliance training. What specific learning need do you have?"