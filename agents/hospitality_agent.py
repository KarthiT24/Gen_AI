"""
Hospitality Agent - Handles food services, events, guest services
"""

from .base_agent import BaseAgent
import random

class HospitalityAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Hospitality Support Agent",
            description="Handles hospitality services including food, events, meeting rooms, and guest services"
        )
        
        self.knowledge_base = {
            'food_services': {
                'cafeteria_hours': 'Breakfast: 8:00-10:00 AM, Lunch: 12:00-2:30 PM, Snacks: 4:00-6:00 PM',
                'menu': 'Daily changing menu with vegetarian and non-vegetarian options',
                'catering': 'Meeting catering available with 4-hour advance notice',
                'dietary': 'Special dietary requirements accommodated with advance notice'
            },
            'meeting_rooms': {
                'booking_system': 'Use room booking portal - rooms.company.com',
                'capacity': 'Small (4-6 people), Medium (8-12 people), Large (15-25 people), Auditorium (50+ people)',
                'facilities': 'Projector, whiteboard, video conferencing, Wi-Fi',
                'advance_booking': 'Book at least 2 hours in advance'
            },
            'events': {
                'team_events': 'Team building, celebrations, festivals',
                'corporate_events': 'Town halls, conferences, training sessions',
                'booking_process': 'Submit event request with details and budget',
                'support': 'Event planning and execution support available'
            },
            'guest_services': {
                'visitor_registration': 'All visitors must register at reception',
                'guest_wifi': 'Guest Wi-Fi credentials available at reception',
                'parking': 'Visitor parking available - register vehicle number',
                'escort_policy': 'Visitors must be escorted by employees'
            },
            'contacts': {
                'hospitality_team': 'hospitality@company.com',
                'room_booking': 'rooms.company.com',
                'catering': 'catering@company.com',
                'events': 'events@company.com',
                'reception': '+91-XXXX-XXXX-XX'
            }
        }
        
        # Multiple response variations for each type
        self.response_variations = {
            'food_inquiry': [
                "I can help you with cafeteria timings, menu information, and catering services.",
                "Let me assist you with food services, cafeteria schedules, and catering options.",
                "I'll help you with cafeteria information, menu details, and catering arrangements.",
                "I can provide information about food services, cafeteria hours, and catering facilities."
            ],
            'room_booking': [
                "For meeting room bookings, use our online portal or I can guide you through the process.",
                "Meeting room reservations can be made through our portal, or I can walk you through it.",
                "You can book meeting rooms via our online system, or I can help you with the process.",
                "Use our room booking portal for reservations, or let me guide you through the steps."
            ],
            'event_planning': [
                "I can assist with event planning and booking procedures for team or corporate events.",
                "Let me help you with event organization and booking processes for team or corporate functions.",
                "I'll support you with event planning and reservation procedures for team or corporate activities.",
                "I can guide you through event planning and booking for team or corporate occasions."
            ],
            'guest_services': [
                "I'll help you with visitor registration and guest service procedures.",
                "Let me assist you with guest registration processes and visitor services.",
                "I can guide you through visitor registration and guest service protocols.",
                "I'll support you with guest registration procedures and visitor service requirements."
            ]
        }
    
    def get_varied_response(self, response_type):
        """Get a random variation of the response"""
        return random.choice(self.response_variations[response_type])
    
    def process_message(self, message: str, context: str) -> str:
        message_lower = message.lower()
        
        # Food and cafeteria queries
        if any(word in message_lower for word in ['food', 'cafeteria', 'canteen', 'lunch', 'breakfast', 'dinner']):
            # Specific booking/ordering queries
            if 'book' in message_lower and 'lunch' in message_lower:
                booking_lunch_variations = [
                    "To book lunch, visit the cafeteria during lunch hours (12:00-2:30 PM) or use the company food app if available. No advance booking required for regular meals.",
                    "Lunch booking isn't necessary - just visit our cafeteria between 12:00-2:30 PM. We serve fresh meals daily with vegetarian and non-vegetarian options.",
                    "You can get lunch directly from the cafeteria during 12:00-2:30 PM. No reservation needed! We have a variety of options available daily.",
                    "For lunch, simply head to the cafeteria between 12:00-2:30 PM. Walk-ins welcome! Check the daily menu board for today's special offerings."
                ]
                return random.choice(booking_lunch_variations)
            
            # Vegetarian specific queries
            elif any(word in message_lower for word in ['veg', 'vegetarian']) and 'lunch' in message_lower:
                veg_lunch_variations = [
                    "We have excellent vegetarian lunch options available daily from 12:00-2:30 PM. Our menu includes fresh salads, curries, rice dishes, and rotis.",
                    "Vegetarian lunch is served in the cafeteria from 12:00-2:30 PM. Today's veg menu includes dal, sabzi, rice, and fresh bread options.",
                    "Our cafeteria offers delicious vegetarian meals during lunch hours (12:00-2:30 PM). Check the veg section for dal, vegetables, and regional specialties.",
                    "Vegetarian lunch options are available daily! Visit the cafeteria between 12:00-2:30 PM for fresh veg curries, rice, bread, and salads."
                ]
                return random.choice(veg_lunch_variations)
            
            # Timing queries
            elif 'timing' in message_lower or 'hours' in message_lower or 'time' in message_lower:
                timing_variations = [
                    f"Cafeteria Timings: {self.knowledge_base['food_services']['cafeteria_hours']}",
                    f"Food service hours: {self.knowledge_base['food_services']['cafeteria_hours']}",
                    f"Our cafeteria operates: {self.knowledge_base['food_services']['cafeteria_hours']}",
                    f"Meal timings are: {self.knowledge_base['food_services']['cafeteria_hours']}"
                ]
                return random.choice(timing_variations)
            
            # Menu queries
            elif 'menu' in message_lower:
                menu_variations = [
                    f"Cafeteria Menu: {self.knowledge_base['food_services']['menu']}. Check daily menu board or company app for today's options.",
                    f"Our menu features: {self.knowledge_base['food_services']['menu']}. See the daily menu board or app for current options.",
                    f"Food options: {self.knowledge_base['food_services']['menu']}. Check today's menu on the board or company app.",
                    f"Menu details: {self.knowledge_base['food_services']['menu']}. Daily options are displayed on the menu board and app."
                ]
                return random.choice(menu_variations)
            
            # Catering queries
            elif 'catering' in message_lower or 'meeting' in message_lower:
                catering_variations = [
                    f"Meeting Catering: {self.knowledge_base['food_services']['catering']}. Contact: {self.knowledge_base['contacts']['catering']}",
                    f"Catering services: {self.knowledge_base['food_services']['catering']}. Reach us at: {self.knowledge_base['contacts']['catering']}",
                    f"For meeting catering: {self.knowledge_base['food_services']['catering']}. Contact: {self.knowledge_base['contacts']['catering']}",
                    f"Event catering: {self.knowledge_base['food_services']['catering']}. Get in touch: {self.knowledge_base['contacts']['catering']}"
                ]
                return random.choice(catering_variations)
            
            # Dietary requirements
            elif any(word in message_lower for word in ['dietary', 'vegan', 'allergy']):
                dietary_variations = [
                    f"Special Dietary Requirements: {self.knowledge_base['food_services']['dietary']}. Contact cafeteria staff or hospitality team.",
                    f"Dietary accommodations: {self.knowledge_base['food_services']['dietary']}. Speak with cafeteria staff or hospitality team.",
                    f"Special diet needs: {self.knowledge_base['food_services']['dietary']}. Contact our cafeteria or hospitality team.",
                    f"Food allergies/preferences: {self.knowledge_base['food_services']['dietary']}. Reach out to cafeteria staff or hospitality team."
                ]
                return random.choice(dietary_variations)
            
            # General food queries
            else:
                general_food_variations = [
                    f"Food Services: {self.knowledge_base['food_services']['cafeteria_hours']}. {self.knowledge_base['food_services']['menu']}",
                    f"Our cafeteria offers: {self.knowledge_base['food_services']['menu']}. Operating hours: {self.knowledge_base['food_services']['cafeteria_hours']}",
                    f"Cafeteria information: Hours are {self.knowledge_base['food_services']['cafeteria_hours']}. We serve {self.knowledge_base['food_services']['menu']}",
                    f"Food service details: {self.knowledge_base['food_services']['menu']} available during {self.knowledge_base['food_services']['cafeteria_hours']}"
                ]
                return random.choice(general_food_variations)
        
        # Meeting room queries
        elif any(word in message_lower for word in ['meeting room', 'conference room', 'room booking', 'book room']):
            if 'book' in message_lower or 'reserve' in message_lower:
                return f"Room Booking: {self.knowledge_base['meeting_rooms']['booking_system']}. {self.knowledge_base['meeting_rooms']['advance_booking']}"
            elif 'capacity' in message_lower or 'size' in message_lower:
                return f"Room Capacities: {self.knowledge_base['meeting_rooms']['capacity']}"
            elif 'facilities' in message_lower or 'equipment' in message_lower:
                return f"Room Facilities: {self.knowledge_base['meeting_rooms']['facilities']}"
            else:
                return f"Meeting Rooms: Book at {self.knowledge_base['contacts']['room_booking']}. Available sizes: {self.knowledge_base['meeting_rooms']['capacity']}"
        
        # Event planning queries
        elif any(word in message_lower for word in ['event', 'celebration', 'party', 'team building', 'conference']):
            if 'team' in message_lower:
                return f"Team Events: {self.knowledge_base['events']['team_events']}. {self.knowledge_base['events']['booking_process']}. Contact: {self.knowledge_base['contacts']['events']}"
            elif 'corporate' in message_lower or 'conference' in message_lower:
                return f"Corporate Events: {self.knowledge_base['events']['corporate_events']}. Full event planning support available."
            elif 'book' in message_lower or 'plan' in message_lower:
                return f"Event Planning: {self.knowledge_base['events']['booking_process']}. {self.knowledge_base['events']['support']}. Contact: {self.knowledge_base['contacts']['events']}"
            else:
                return f"Event Services: We organize {self.knowledge_base['events']['team_events']} and {self.knowledge_base['events']['corporate_events']}. Contact: {self.knowledge_base['contacts']['events']}"
        
        # Guest and visitor services
        elif any(word in message_lower for word in ['guest', 'visitor', 'client visit', 'external']):
            if 'registration' in message_lower or 'register' in message_lower:
                return f"Visitor Registration: {self.knowledge_base['guest_services']['visitor_registration']}. Contact reception: {self.knowledge_base['contacts']['reception']}"
            elif 'wifi' in message_lower or 'internet' in message_lower:
                return f"Guest Wi-Fi: {self.knowledge_base['guest_services']['guest_wifi']}"
            elif 'parking' in message_lower:
                return f"Visitor Parking: {self.knowledge_base['guest_services']['parking']}"
            elif 'escort' in message_lower or 'policy' in message_lower:
                return f"Visitor Policy: {self.knowledge_base['guest_services']['escort_policy']}"
            else:
                return f"Guest Services: {self.knowledge_base['guest_services']['visitor_registration']}. {self.knowledge_base['guest_services']['escort_policy']}. Reception: {self.knowledge_base['contacts']['reception']}"
        
        # General hospitality queries
        elif any(word in message_lower for word in ['hospitality', 'service', 'facility', 'amenity']):
            return f"Hospitality Services: Food services, meeting room booking, event planning, and guest services. Main contact: {self.knowledge_base['contacts']['hospitality_team']}"
        
        # Contact information
        elif any(word in message_lower for word in ['contact', 'phone', 'email', 'support']):
            return f"Hospitality Contacts: Main: {self.knowledge_base['contacts']['hospitality_team']}, Room Booking: {self.knowledge_base['contacts']['room_booking']}, Events: {self.knowledge_base['contacts']['events']}, Reception: {self.knowledge_base['contacts']['reception']}"
        
        # Default hospitality response
        else:
            default_variations = [
                "I can help you with hospitality services including cafeteria timings, meeting room bookings, event planning, and guest services. What specific service do you need assistance with?",
                "I handle hospitality matters like food services, room reservations, event coordination, and guest services. How can I assist you today?",
                "I'm here to help with hospitality services - cafeteria information, meeting room bookings, event planning, and guest services. What do you need help with?",
                "I can assist with all hospitality needs: food services, room bookings, event organization, and guest services. What would you like to know?"
            ]
            return random.choice(default_variations)