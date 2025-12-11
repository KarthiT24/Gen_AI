"""
Agent Orchestrator - Routes requests to appropriate agents and manages responses
"""

import time
from typing import Dict, Any
import logging
from .base_agent import BaseAgent
from .hr_agent import HRAgent
from .hardware_it_agent import HardwareITAgent
from .software_it_agent import SoftwareITAgent
from .academy_agent import AcademyAgent
from .onboarding_agent import OnboardingAgent
from .transport_agent import TransportAgent
from .hospitality_agent import HospitalityAgent

logger = logging.getLogger(__name__)

class AgentOrchestrator:
    def __init__(self):
        self.agents = {
            'hr': HRAgent(),
            'hardware_it': HardwareITAgent(),
            'software_it': SoftwareITAgent(),
            'academy': AcademyAgent(),
            'onboarding': OnboardingAgent(),
            'transport': TransportAgent(),
            'hospitality': HospitalityAgent()
        }
        
        self.current_agent = None
        self.conversation_context = []
    
    def process_request(self, message: str, context: Dict, agent_type: str, confidence: float) -> Dict[str, Any]:
        """
        Process user request and route to appropriate agent
        """
        start_time = time.time()
        
        try:
            # Handle unknown context
            if agent_type == 'unknown' or confidence < 0.5:
                return self._handle_unknown_context(message, start_time)
            
            # Handle finance queries (not implemented agent)
            if agent_type == 'finance':
                return self._handle_finance_context(message, start_time)
            
            # Get appropriate agent
            agent = self.agents.get(agent_type)
            if not agent:
                return self._handle_unknown_context(message, start_time)
            
            # Switch agent if different from current
            if self.current_agent != agent_type:
                self._switch_agent(agent_type)
            
            # Process message with agent
            context_str = context.get('context', f'{agent_type}_query') if isinstance(context, dict) else str(context)
            response = agent.process_message(message, context_str)
            
            # Update conversation context
            self.conversation_context.append({
                'message': message,
                'agent': agent_type,
                'context': context_str,
                'timestamp': time.time()
            })
            
            processing_time = time.time() - start_time
            
            return {
                'response': response,
                'agent_info': {
                    'name': agent.name,
                    'type': agent_type,
                    'description': agent.description,
                    'switched': self.current_agent != agent_type
                },
                'processing_time': round(processing_time, 3),
                'analysis_method': context.get('method', 'unknown') if isinstance(context, dict) else 'unknown',
                'reasoning': context.get('reasoning', 'No reasoning provided') if isinstance(context, dict) else 'No reasoning provided'
            }
            
        except Exception as e:
            logger.error(f"Error in orchestrator: {str(e)}")
            return self._handle_error(message, str(e), start_time)
    
    def _switch_agent(self, new_agent_type: str):
        """Switch to a different agent"""
        logger.info(f"Switching from {self.current_agent} to {new_agent_type}")
        self.current_agent = new_agent_type
    
    def _handle_unknown_context(self, message: str, start_time: float) -> Dict[str, Any]:
        """Handle queries that don't match any agent context"""
        processing_time = time.time() - start_time
        
        return {
            'response': "I'm sorry, but I don't have the context to help with that query. I can assist you with HR, IT (Hardware/Software), Academy, Onboarding, Transport, and Hospitality related questions. Could you please rephrase your question or ask about one of these areas?",
            'agent_info': {
                'name': 'System',
                'type': 'unknown',
                'description': 'No matching agent found',
                'switched': False
            },
            'processing_time': round(processing_time, 3)
        }
    
    def _handle_finance_context(self, message: str, start_time: float) -> Dict[str, Any]:
        """Handle finance-related queries (placeholder for future implementation)"""
        processing_time = time.time() - start_time
        
        return {
            'response': "I understand you're asking about finance-related matters like reimbursements or expenses. Currently, the Finance Support Agent is not available. Please contact the Finance team directly or check the employee portal for finance-related procedures.",
            'agent_info': {
                'name': 'Finance Agent (Unavailable)',
                'type': 'finance',
                'description': 'Finance support agent - currently not implemented',
                'switched': True
            },
            'processing_time': round(processing_time, 3)
        }
    
    def _handle_error(self, message: str, error: str, start_time: float) -> Dict[str, Any]:
        """Handle processing errors"""
        processing_time = time.time() - start_time
        
        return {
            'response': "I encountered an error while processing your request. Please try again or contact IT support if the issue persists.",
            'agent_info': {
                'name': 'Error Handler',
                'type': 'error',
                'description': f'Error: {error}',
                'switched': False
            },
            'processing_time': round(processing_time, 3)
        }