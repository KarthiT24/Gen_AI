"""
Transport Agent - Handles cab booking, shuttle schedules, transport services
"""

from .base_agent import BaseAgent
import random

class TransportAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Transport Support Agent",
            description="Handles transport-related queries including cab booking and shuttle services"
        )
        
        self.knowledge_base = {
            'cab_booking': {
                'process': 'Use company transport app or call transport desk',
                'advance_booking': '2 hours minimum for advance booking',
                'emergency': 'Call transport helpline for emergency bookings',
                'contact': 'Transport Desk: +91-XXXX-XXXX-XX'
            },
            'shuttle_schedule': {
                'morning_pickup': '8:00 AM, 8:30 AM, 9:00 AM',
                'evening_drop': '6:00 PM, 6:30 PM, 7:00 PM, 8:00 PM',
                'routes': 'Route A: City Center, Route B: Tech Park, Route C: Residential Area'
            },
            'policies': {
                'eligibility': 'All employees are eligible for transport facility',
                'cost': 'Subsidized transport - Rs. 50 per trip',
                'cancellation': 'Cancel at least 1 hour before pickup'
            }
        }
        
        # Multiple response variations for each type
        self.response_variations = {
            'cab_booking': [
                "To book a cab, you can use the company transport app or call our transport desk. For advance bookings, please book at least 2 hours ahead.",
                "You can book cabs through our transport app or by calling the transport desk. Remember to book at least 2 hours in advance for scheduled trips.",
                "Cab booking is available via the company transport app or transport desk phone. Please allow at least 2 hours for advance bookings.",
                "Use our transport app or call the transport desk to book a cab. For planned trips, make sure to book at least 2 hours beforehand."
            ],
            'shuttle_info': [
                "Our shuttle service runs on fixed routes with multiple pickup and drop times. Check the transport app for real-time schedules.",
                "We operate shuttle services on set routes with various pickup and drop-off times. The transport app shows live schedule updates.",
                "Shuttle services follow fixed routes and schedules. You can view current timings and routes in the transport app.",
                "Our shuttles run on predetermined routes with multiple time slots. Real-time schedule information is available in the transport app."
            ],
            'emergency_transport': [
                "For emergency transport needs, please call our 24/7 transport helpline immediately.",
                "In case of transport emergencies, contact our round-the-clock transport helpline right away.",
                "For urgent transport requirements, call our 24/7 emergency transport helpline.",
                "Emergency transport is available 24/7 - call our transport helpline for immediate assistance."
            ],
            'transport_policy': [
                "All employees can avail transport facility at subsidized rates. Please check the transport policy for detailed guidelines.",
                "Transport facilities are available to all employees at subsidized costs. Refer to the transport policy for complete details.",
                "Every employee is eligible for our subsidized transport services. The transport policy has all the detailed guidelines.",
                "Our transport facility is available to all staff at subsidized rates. Check the transport policy document for full information."
            ]
        }
    
    def get_varied_response(self, response_type):
        """Get a random variation of the response"""
        return random.choice(self.response_variations[response_type])
    
    def process_message(self, message: str, context: str) -> str:
        message_lower = message.lower()
        
        # Cab booking queries
        if any(word in message_lower for word in ['cab', 'taxi', 'book', 'booking']):
            if 'how' in message_lower or 'procedure' in message_lower:
                procedure_variations = [
                    f"{self.get_varied_response('cab_booking')} {self.knowledge_base['cab_booking']['process']}. Contact: {self.knowledge_base['cab_booking']['contact']}",
                    f"Cab booking procedure: {self.knowledge_base['cab_booking']['process']}. {self.get_varied_response('cab_booking')} Contact: {self.knowledge_base['cab_booking']['contact']}",
                    f"Here's how to book a cab: {self.knowledge_base['cab_booking']['process']}. {self.get_varied_response('cab_booking')} Reach us at: {self.knowledge_base['cab_booking']['contact']}"
                ]
                return random.choice(procedure_variations)
            elif 'advance' in message_lower:
                advance_variations = [
                    f"For advance cab booking: {self.knowledge_base['cab_booking']['advance_booking']}. You can book through the transport app or by calling the transport desk.",
                    f"Advance booking requires {self.knowledge_base['cab_booking']['advance_booking']}. Use the transport app or contact the transport desk.",
                    f"To book cabs in advance: Allow {self.knowledge_base['cab_booking']['advance_booking']}. Book via the transport app or call the desk."
                ]
                return random.choice(advance_variations)
            elif 'emergency' in message_lower:
                emergency_variations = [
                    f"For emergency cab booking: {self.knowledge_base['cab_booking']['emergency']}. Contact: {self.knowledge_base['cab_booking']['contact']}",
                    f"Emergency cabs: {self.knowledge_base['cab_booking']['emergency']}. Reach us at: {self.knowledge_base['cab_booking']['contact']}",
                    f"In urgent situations: {self.knowledge_base['cab_booking']['emergency']}. Call: {self.knowledge_base['cab_booking']['contact']}"
                ]
                return random.choice(emergency_variations)
            else:
                return self.get_varied_response('cab_booking')
        
        # Shuttle service queries
        elif any(word in message_lower for word in ['shuttle', 'bus', 'pickup', 'drop']):
            if 'schedule' in message_lower or 'time' in message_lower:
                schedule_variations = [
                    f"Shuttle Schedule - Morning Pickups: {self.knowledge_base['shuttle_schedule']['morning_pickup']}, Evening Drops: {self.knowledge_base['shuttle_schedule']['evening_drop']}",
                    f"Our shuttle timings: Morning departures at {self.knowledge_base['shuttle_schedule']['morning_pickup']}, Evening returns at {self.knowledge_base['shuttle_schedule']['evening_drop']}",
                    f"Shuttle times: Mornings - {self.knowledge_base['shuttle_schedule']['morning_pickup']}, Evenings - {self.knowledge_base['shuttle_schedule']['evening_drop']}"
                ]
                return random.choice(schedule_variations)
            elif 'route' in message_lower:
                route_variations = [
                    f"Available Routes: {self.knowledge_base['shuttle_schedule']['routes']}. Check the transport app for detailed route maps and stops.",
                    f"Our shuttle routes: {self.knowledge_base['shuttle_schedule']['routes']}. The transport app has detailed maps and stop information.",
                    f"Shuttle routes include: {self.knowledge_base['shuttle_schedule']['routes']}. Use the transport app for route details and stops."
                ]
                return random.choice(route_variations)
            else:
                return self.get_varied_response('shuttle_info')
        
        # Transport policy queries
        elif any(word in message_lower for word in ['policy', 'cost', 'price', 'eligibility']):
            if 'cost' in message_lower or 'price' in message_lower:
                cost_variations = [
                    f"Transport Cost: {self.knowledge_base['policies']['cost']}. This is a subsidized rate for all employees.",
                    f"Our transport pricing: {self.knowledge_base['policies']['cost']}. These are subsidized rates available to all staff.",
                    f"Transport charges: {self.knowledge_base['policies']['cost']}. Company subsidizes these rates for employees."
                ]
                return random.choice(cost_variations)
            elif 'eligibility' in message_lower:
                eligibility_variations = [
                    f"Transport Eligibility: {self.knowledge_base['policies']['eligibility']}",
                    f"Who can use transport: {self.knowledge_base['policies']['eligibility']}",
                    f"Eligibility criteria: {self.knowledge_base['policies']['eligibility']}"
                ]
                return random.choice(eligibility_variations)
            elif 'cancel' in message_lower:
                cancel_variations = [
                    f"Cancellation Policy: {self.knowledge_base['policies']['cancellation']}",
                    f"To cancel transport: {self.knowledge_base['policies']['cancellation']}",
                    f"Cancellation rule: {self.knowledge_base['policies']['cancellation']}"
                ]
                return random.choice(cancel_variations)
            else:
                return self.get_varied_response('transport_policy')
        
        # Route and location queries
        elif any(word in message_lower for word in ['route', 'location', 'pickup point', 'drop point']):
            location_variations = [
                f"Available Routes: {self.knowledge_base['shuttle_schedule']['routes']}. For specific pickup/drop points, please check the transport app or contact the transport desk.",
                f"Our routes cover: {self.knowledge_base['shuttle_schedule']['routes']}. Check the transport app for exact pickup/drop locations or call the transport desk.",
                f"Route information: {self.knowledge_base['shuttle_schedule']['routes']}. Use the transport app or contact the desk for specific stop details."
            ]
            return random.choice(location_variations)
        
        # Contact information
        elif any(word in message_lower for word in ['contact', 'phone', 'helpline', 'support']):
            contact_variations = [
                f"Transport Support Contact: {self.knowledge_base['cab_booking']['contact']}. You can also use the company transport app for bookings and inquiries.",
                f"Reach our transport team: {self.knowledge_base['cab_booking']['contact']}. The company transport app is also available for bookings and support.",
                f"Contact details: {self.knowledge_base['cab_booking']['contact']}. Use the transport app for bookings or contact us directly."
            ]
            return random.choice(contact_variations)
        
        # Default transport response
        else:
            default_variations = [
                "I can help you with transport services including cab booking, shuttle schedules, routes, and transport policies. What specific information do you need about our transport services?",
                "I handle transport-related queries like cab bookings, shuttle timings, route information, and transport policies. How can I assist you today?",
                "I'm here to help with transport services - cab booking, shuttle schedules, routes, and policies. What transport information are you looking for?",
                "I can assist with all transport matters: cab bookings, shuttle services, route details, and transport policies. What would you like to know?"
            ]
            return random.choice(default_variations)