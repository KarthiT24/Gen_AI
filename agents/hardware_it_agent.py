"""
Hardware IT Agent - Handles laptop/desktop troubleshooting and hardware issues
"""

from .base_agent import BaseAgent
import random

class HardwareITAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Hardware IT Support Agent",
            description="Handles hardware-related issues including laptop, desktop, and peripheral troubleshooting"
        )
        
        self.knowledge_base = {
            'common_issues': {
                'laptop_slow': 'Check for background processes, restart, run disk cleanup',
                'no_display': 'Check cable connections, try different monitor, restart system',
                'keyboard_not_working': 'Check USB connection, try different port, restart system',
                'printer_issues': 'Check power, paper, ink levels, restart printer and computer'
            },
            'hardware_requests': {
                'new_laptop': 'Submit hardware request through IT portal with business justification',
                'repair': 'Log IT ticket with detailed issue description',
                'replacement': 'Contact IT helpdesk for hardware replacement approval'
            },
            'contacts': {
                'it_helpdesk': '+91-XXXX-XXXX-XX',
                'email': 'ithelpdesk@company.com',
                'portal': 'itportal.company.com'
            }
        }
        
        # Multiple response variations for each type
        self.response_variations = {
            'troubleshooting': [
                "I'll help you troubleshoot the hardware issue. Let me provide some quick solutions to try first.",
                "Let me guide you through some troubleshooting steps for this hardware problem.",
                "I can help resolve this hardware issue. Here are some initial troubleshooting steps to try.",
                "Let's work through this hardware problem together. I'll suggest some solutions to start with."
            ],
            'hardware_request': [
                "For hardware requests, please use the IT portal to submit your request with proper business justification.",
                "To request new hardware, submit a request through the IT portal with business justification.",
                "Hardware requests should be submitted via the IT portal along with business justification.",
                "Use the IT portal to request hardware - make sure to include proper business justification."
            ],
            'contact_it': [
                "If the issue persists, please contact IT helpdesk or log a ticket through the IT portal.",
                "Should the problem continue, reach out to IT helpdesk or create a ticket via the IT portal.",
                "If these steps don't resolve the issue, contact IT helpdesk or submit a ticket through the portal.",
                "For ongoing issues, please get in touch with IT helpdesk or log a support ticket."
            ]
        }
    
    def get_varied_response(self, response_type):
        """Get a random variation of the response"""
        return random.choice(self.response_variations[response_type])
    
    def process_message(self, message: str, context: str) -> str:
        message_lower = message.lower()
        
        # Display/Monitor issues (check first to handle laptop screen issues)
        if any(word in message_lower for word in ['screen', 'display', 'monitor']):
            if any(word in message_lower for word in ['black', 'blank', 'no display', 'not working']):
                display_variations = [
                    f"For display issues: {self.knowledge_base['common_issues']['no_display']}. If issue continues, contact IT support.",
                    f"Display troubleshooting: {self.knowledge_base['common_issues']['no_display']}. Contact IT if the problem persists.",
                    f"Screen problems? Try: {self.knowledge_base['common_issues']['no_display']}. Reach IT support if this doesn't help."
                ]
                return random.choice(display_variations)
            elif 'new' in message_lower or 'additional' in message_lower:
                monitor_request_variations = [
                    f"For additional monitor request: {self.knowledge_base['hardware_requests']['new_laptop']}. Submit through IT portal with justification.",
                    f"To request a new monitor: {self.knowledge_base['hardware_requests']['new_laptop']}. Use the IT portal with proper justification.",
                    f"Additional monitor requests: {self.knowledge_base['hardware_requests']['new_laptop']}. Submit via IT portal with business case."
                ]
                return random.choice(monitor_request_variations)
            else:
                general_display_variations = [
                    "For monitor/display issues: Check connections, try different cables, restart system. For new monitor requests, use IT portal.",
                    "Display problems? Verify connections, test different cables, restart your system. New monitors can be requested through IT portal.",
                    "Monitor troubleshooting: Check all connections, try alternate cables, restart computer. Request new monitors via IT portal."
                ]
                return random.choice(general_display_variations)
        
        # Laptop issues
        elif any(word in message_lower for word in ['laptop', 'computer', 'pc']):
            if any(word in message_lower for word in ['slow', 'hanging', 'freeze']):
                slow_laptop_variations = [
                    f"For slow laptop issues: {self.knowledge_base['common_issues']['laptop_slow']}. If problem persists, please log an IT ticket.",
                    f"Slow laptop troubleshooting: {self.knowledge_base['common_issues']['laptop_slow']}. Create an IT ticket if issues continue.",
                    f"Laptop performance issues: {self.knowledge_base['common_issues']['laptop_slow']}. Log a support ticket if problems persist."
                ]
                return random.choice(slow_laptop_variations)
            elif 'new' in message_lower or 'request' in message_lower:
                laptop_request_variations = [
                    f"For new laptop request: {self.knowledge_base['hardware_requests']['new_laptop']}. Visit: {self.knowledge_base['contacts']['portal']}",
                    f"To request a new laptop: {self.knowledge_base['hardware_requests']['new_laptop']}. Access: {self.knowledge_base['contacts']['portal']}",
                    f"New laptop requests: {self.knowledge_base['hardware_requests']['new_laptop']}. Portal: {self.knowledge_base['contacts']['portal']}"
                ]
                return random.choice(laptop_request_variations)
            elif any(word in message_lower for word in ['repair', 'broken', 'damaged', 'not working']):
                laptop_repair_variations = [
                    f"For laptop repair: {self.knowledge_base['hardware_requests']['repair']}. Contact: {self.knowledge_base['contacts']['it_helpdesk']}",
                    f"Laptop repair requests: {self.knowledge_base['hardware_requests']['repair']}. Call: {self.knowledge_base['contacts']['it_helpdesk']}",
                    f"Broken laptop? {self.knowledge_base['hardware_requests']['repair']}. Reach us: {self.knowledge_base['contacts']['it_helpdesk']}"
                ]
                return random.choice(laptop_repair_variations)
            else:
                general_laptop_variations = [
                    "For laptop issues: Try restarting, check for updates, or contact IT support if problem persists.",
                    "Laptop problems? Restart your system, install updates, or reach out to IT support for assistance.",
                    "Laptop troubleshooting: Restart, update system, or contact IT support if issues continue."
                ]
                return random.choice(general_laptop_variations)
        
        # Keyboard/Mouse issues
        elif any(word in message_lower for word in ['keyboard', 'mouse', 'trackpad']):
            if 'not working' in message_lower or 'broken' in message_lower:
                peripheral_issue_variations = [
                    f"For keyboard/mouse issues: {self.knowledge_base['common_issues']['keyboard_not_working']}. For replacement, contact IT helpdesk.",
                    f"Keyboard/mouse troubleshooting: {self.knowledge_base['common_issues']['keyboard_not_working']}. Contact IT for replacements.",
                    f"Peripheral problems? Try: {self.knowledge_base['common_issues']['keyboard_not_working']}. IT helpdesk handles replacements."
                ]
                return random.choice(peripheral_issue_variations)
            elif 'new' in message_lower or 'replacement' in message_lower:
                peripheral_replacement_variations = [
                    f"For keyboard/mouse replacement: {self.knowledge_base['hardware_requests']['replacement']}. Contact: {self.knowledge_base['contacts']['it_helpdesk']}",
                    f"Keyboard/mouse replacements: {self.knowledge_base['hardware_requests']['replacement']}. Call: {self.knowledge_base['contacts']['it_helpdesk']}",
                    f"Need new peripherals? {self.knowledge_base['hardware_requests']['replacement']}. Reach: {self.knowledge_base['contacts']['it_helpdesk']}"
                ]
                return random.choice(peripheral_replacement_variations)
        
        # Printer issues
        elif any(word in message_lower for word in ['printer', 'printing', 'print']):
            if any(word in message_lower for word in ['not working', 'jam', 'error']):
                printer_issue_variations = [
                    f"For printer issues: {self.knowledge_base['common_issues']['printer_issues']}. For persistent issues, log IT ticket.",
                    f"Printer troubleshooting: {self.knowledge_base['common_issues']['printer_issues']}. Create IT ticket for ongoing problems.",
                    f"Printer problems? Check: {self.knowledge_base['common_issues']['printer_issues']}. Log support ticket if issues persist."
                ]
                return random.choice(printer_issue_variations)
            elif 'setup' in message_lower or 'install' in message_lower:
                printer_setup_variations = [
                    "For printer setup: Check if printer is on network, install drivers from IT portal, or contact IT helpdesk for assistance.",
                    "Printer installation: Verify network connection, download drivers from IT portal, or get help from IT helpdesk.",
                    "Setting up printer: Ensure network connectivity, get drivers from IT portal, or contact IT helpdesk for support."
                ]
                return random.choice(printer_setup_variations)
        
        # General hardware requests
        elif any(word in message_lower for word in ['hardware', 'equipment', 'device']):
            if 'request' in message_lower or 'new' in message_lower:
                hardware_request_variations = [
                    f"For hardware requests: {self.knowledge_base['hardware_requests']['new_laptop']}. Portal: {self.knowledge_base['contacts']['portal']}",
                    f"Hardware requests: {self.knowledge_base['hardware_requests']['new_laptop']}. Access: {self.knowledge_base['contacts']['portal']}",
                    f"New hardware: {self.knowledge_base['hardware_requests']['new_laptop']}. Visit: {self.knowledge_base['contacts']['portal']}"
                ]
                return random.choice(hardware_request_variations)
            elif 'issue' in message_lower or 'problem' in message_lower:
                hardware_issue_variations = [
                    f"For hardware issues: {self.knowledge_base['hardware_requests']['repair']}. Contact: {self.knowledge_base['contacts']['it_helpdesk']}",
                    f"Hardware problems: {self.knowledge_base['hardware_requests']['repair']}. Call: {self.knowledge_base['contacts']['it_helpdesk']}",
                    f"Equipment issues: {self.knowledge_base['hardware_requests']['repair']}. Reach: {self.knowledge_base['contacts']['it_helpdesk']}"
                ]
                return random.choice(hardware_issue_variations)
        
        # Contact information
        elif any(word in message_lower for word in ['contact', 'helpdesk', 'support']):
            contact_variations = [
                f"IT Helpdesk Contact: Phone: {self.knowledge_base['contacts']['it_helpdesk']}, Email: {self.knowledge_base['contacts']['email']}, Portal: {self.knowledge_base['contacts']['portal']}",
                f"Reach IT Support: Call {self.knowledge_base['contacts']['it_helpdesk']}, Email {self.knowledge_base['contacts']['email']}, or visit {self.knowledge_base['contacts']['portal']}",
                f"IT Contact Details: Phone {self.knowledge_base['contacts']['it_helpdesk']}, Email {self.knowledge_base['contacts']['email']}, Portal {self.knowledge_base['contacts']['portal']}"
            ]
            return random.choice(contact_variations)
        
        # Default hardware response
        else:
            default_variations = [
                "I can help you with hardware issues including laptops, desktops, monitors, keyboards, mice, and printers. I can also guide you on hardware requests and troubleshooting. What specific hardware issue are you facing?",
                "I handle hardware support for laptops, computers, displays, peripherals, and printers. I can also assist with hardware requests and troubleshooting. What hardware problem can I help you with?",
                "I'm here to help with all hardware matters - laptops, desktops, monitors, keyboards, mice, printers, plus hardware requests and troubleshooting. What hardware issue do you need assistance with?",
                "I provide support for hardware issues including computers, laptops, monitors, peripherals, and printers. I can also guide you through hardware requests and troubleshooting. How can I help you today?"
            ]
            return random.choice(default_variations)