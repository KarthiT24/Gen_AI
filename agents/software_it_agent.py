"""
Software IT Agent - Handles application issues, software troubleshooting
"""

from .base_agent import BaseAgent
import random

class SoftwareITAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Software IT Support Agent",
            description="Handles software-related issues including applications, installations, and software troubleshooting"
        )
        
        self.knowledge_base = {
            'common_software': {
                'office_suite': 'Microsoft Office 365 - Word, Excel, PowerPoint, Outlook',
                'communication': 'Microsoft Teams, Zoom, Slack',
                'browsers': 'Chrome, Firefox, Edge',
                'development': 'Visual Studio Code, Git, Docker',
                'security': 'Antivirus, VPN Client, Firewall'
            },
            'common_issues': {
                'software_not_opening': 'Restart application, check for updates, restart computer',
                'installation_failed': 'Run as administrator, check system requirements, clear temp files',
                'license_expired': 'Contact IT for license renewal or software alternatives',
                'slow_performance': 'Close unnecessary applications, check for malware, restart system'
            },
            'installation_process': {
                'approved_software': 'Check approved software list on IT portal',
                'request_new': 'Submit software request with business justification',
                'self_service': 'Use Software Center for approved applications'
            },
            'contacts': {
                'it_helpdesk': '+91-XXXX-XXXX-XX',
                'email': 'ithelpdesk@company.com',
                'software_portal': 'softwarecenter.company.com'
            }
        }
        
        # Multiple response variations for each type
        self.response_variations = {
            'troubleshooting': [
                "Let me help you troubleshoot this software issue with some common solutions.",
                "I'll guide you through some troubleshooting steps for this software problem.",
                "Let's work through this software issue together with some proven solutions.",
                "I can help resolve this software problem. Here are some troubleshooting steps to try."
            ],
            'installation_help': [
                "For software installation, please check our approved software list first, then use Software Center or contact IT.",
                "Software installation: First verify it's on our approved list, then use Software Center or reach out to IT.",
                "To install software: Check the approved software list, use Software Center, or contact IT for assistance.",
                "Installing software: Start with our approved list, then use Software Center or get IT support."
            ],
            'license_issue': [
                "For software licensing issues, please contact IT helpdesk as this requires administrative access.",
                "Software licensing problems need IT helpdesk assistance due to administrative requirements.",
                "Licensing issues require IT helpdesk support since they need administrative privileges.",
                "Contact IT helpdesk for licensing matters - they handle these administrative tasks."
            ]
        }
    
    def get_varied_response(self, response_type):
        """Get a random variation of the response"""
        return random.choice(self.response_variations[response_type])
    
    def process_message(self, message: str, context: str) -> str:
        message_lower = message.lower()
        
        # Office applications
        if any(word in message_lower for word in ['office', 'word', 'excel', 'powerpoint', 'outlook']):
            if any(word in message_lower for word in ['not opening', 'crash', 'error']):
                return f"For Office application issues: {self.knowledge_base['common_issues']['software_not_opening']}. If problem persists, try repairing Office installation from Control Panel."
            elif 'install' in message_lower:
                office_install_variations = [
                    f"Office 365 is pre-installed on company devices. If missing, use Software Center or contact IT helpdesk: {self.knowledge_base['contacts']['it_helpdesk']}",
                    f"Office 365 comes pre-installed on all company computers. If it's not available, check Software Center or reach IT helpdesk: {self.knowledge_base['contacts']['it_helpdesk']}",
                    f"All company devices have Office 365 pre-installed. If you can't find it, try Software Center or contact IT support: {self.knowledge_base['contacts']['it_helpdesk']}",
                    f"Office 365 should be pre-installed on your work device. If it's missing, use Software Center or get help from IT: {self.knowledge_base['contacts']['it_helpdesk']}"
                ]
                return random.choice(office_install_variations)
            elif 'license' in message_lower:
                return f"For Office licensing issues: {self.common_responses['license_issue']} Contact: {self.knowledge_base['contacts']['email']}"
        
        # Communication tools
        elif any(word in message_lower for word in ['teams', 'zoom', 'slack', 'skype']):
            if 'install' in message_lower:
                return f"Communication tools like Teams and Zoom are available in Software Center: {self.knowledge_base['contacts']['software_portal']}"
            elif any(word in message_lower for word in ['not working', 'connection', 'audio', 'video']):
                return "For communication app issues: Check internet connection, restart application, check audio/video settings, update to latest version."
        
        # Browser issues
        elif any(word in message_lower for word in ['browser', 'chrome', 'firefox', 'edge', 'internet']):
            if any(word in message_lower for word in ['slow', 'crash', 'not loading']):
                return "For browser issues: Clear cache and cookies, disable extensions, restart browser, check for updates. If problem persists, try different browser."
            elif 'install' in message_lower:
                return f"Browsers are available in Software Center: {self.knowledge_base['contacts']['software_portal']}. Chrome and Firefox are pre-approved."
        
        # VPN and security
        elif any(word in message_lower for word in ['vpn', 'antivirus', 'firewall', 'security']):
            if 'vpn' in message_lower:
                return "For VPN issues: Check internet connection, restart VPN client, try different server location. For VPN setup, contact IT helpdesk."
            elif 'antivirus' in message_lower:
                return "Antivirus is managed centrally. If you suspect malware or have security concerns, contact IT immediately for assistance."
        
        # Software installation
        elif any(word in message_lower for word in ['install', 'installation', 'software', 'application', 'app']):
            if 'install' in message_lower or 'new software' in message_lower:
                return f"For software installation: 1) Check approved software list, 2) Use Software Center for self-service, 3) Submit request for new software. Portal: {self.knowledge_base['contacts']['software_portal']}"
            elif 'failed' in message_lower or 'error' in message_lower:
                return f"For installation failures: {self.knowledge_base['common_issues']['installation_failed']}. If issue continues, contact IT support."
        
        # License issues
        elif any(word in message_lower for word in ['license', 'activation', 'expired', 'subscription']):
            return f"For software licensing issues: {self.common_responses['license_issue']} Contact: {self.knowledge_base['contacts']['email']}"
        
        # Performance issues
        elif any(word in message_lower for word in ['slow', 'performance', 'hanging', 'freeze']):
            return f"For software performance issues: {self.knowledge_base['common_issues']['slow_performance']}. Also check available disk space and RAM usage."
        
        # Updates
        elif any(word in message_lower for word in ['update', 'upgrade', 'version']):
            return "For software updates: Most software updates automatically. For manual updates, check within the application or use Software Center. Critical updates are pushed centrally."
        
        # Default software response
        else:
            return "I can help you with software issues including Office applications, browsers, communication tools, installations, licensing, and troubleshooting. What specific software issue are you experiencing?"