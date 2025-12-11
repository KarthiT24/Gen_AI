"""
Base Agent Class - Template for all specialized agents
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Any
import logging

logger = logging.getLogger(__name__)

class BaseAgent(ABC):
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.knowledge_base = {}
        self.common_responses = {}
    
    @abstractmethod
    def process_message(self, message: str, context: str) -> str:
        """Process user message and return appropriate response"""
        pass
    
    def _get_response_template(self, category: str) -> str:
        """Get response template for specific category"""
        return self.common_responses.get(category, "I can help you with that. Let me provide you with the information.")
    
    def _log_interaction(self, message: str, response: str):
        """Log agent interaction for debugging"""
        logger.info(f"{self.name} - Message: {message[:50]}... Response: {response[:50]}...")