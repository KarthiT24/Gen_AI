"""
Context Analyzer - Determines which agent should handle the user query
Uses Google Vertex AI (Gemini) for intelligent context analysis
"""

import re
import os
import json
from typing import Dict, List, Tuple
import logging
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Optional imports for Vertex AI
try:
    from google.cloud import aiplatform
    from vertexai.generative_models import GenerativeModel
    VERTEX_AI_AVAILABLE = True
except ImportError:
    VERTEX_AI_AVAILABLE = False
    aiplatform = None
    GenerativeModel = None

logger = logging.getLogger(__name__)

class ContextAnalyzer:
    def __init__(self):
        # Initialize Vertex AI
        self.project_id = os.getenv('GOOGLE_CLOUD_PROJECT')
        self.location = os.getenv('VERTEX_AI_LOCATION', 'us-central1')
        self.api_key = os.getenv('VERTEX_AI_API_KEY')
        
        # Initialize AI Platform if credentials are available
        self.ai_model = None
        self.use_ai = False
        
        try:
            if self.api_key:
                # Use Google Generative AI with API key (simpler method)
                try:
                    import google.generativeai as genai
                    genai.configure(api_key=self.api_key)
                    self.ai_model = genai.GenerativeModel('gemini-2.5-flash')
                    self.use_ai = True
                    self.auth_method = 'api_key'
                    logger.info("✅ Gemini AI initialized with API key")
                except ImportError:
                    logger.warning("⚠️ google-generativeai library not installed, falling back to keyword matching")
                    self.use_ai = False
            elif VERTEX_AI_AVAILABLE and self.project_id:
                # Use Vertex AI with service account
                aiplatform.init(project=self.project_id, location=self.location)
                self.ai_model = GenerativeModel("gemini-1.5-flash")
                self.use_ai = True
                self.auth_method = 'service_account'
                logger.info("✅ Vertex AI initialized with service account")
            elif not VERTEX_AI_AVAILABLE and not self.api_key:
                logger.warning("⚠️ Neither Vertex AI libraries nor API key configured, falling back to keyword matching")
            else:
                logger.warning("⚠️ No valid authentication method found, falling back to keyword matching")
        except Exception as e:
            logger.warning(f"⚠️ AI initialization failed: {str(e)}, falling back to keyword matching")
            self.use_ai = False
        
        # Fallback keyword system
        self.agent_keywords = {
            'hr': [
                'payroll', 'salary', 'leave', 'vacation', 'sick leave', 'hr policy', 
                'employee handbook', 'benefits', 'insurance', 'appraisal', 'performance',
                'resignation', 'termination', 'holiday', 'attendance', 'timesheet'
            ],
            'hardware_it': [
                'laptop', 'desktop', 'computer', 'hardware', 'monitor', 'keyboard',
                'mouse', 'printer', 'scanner', 'cpu', 'ram', 'memory', 'hard disk',
                'ssd', 'graphics card', 'motherboard', 'power supply', 'repair'
            ],
            'software_it': [
                'software', 'application', 'app', 'program', 'install', 'uninstall',
                'update', 'upgrade', 'license', 'antivirus', 'firewall', 'vpn',
                'email', 'outlook', 'teams', 'zoom', 'browser', 'chrome', 'firefox'
            ],
            'academy': [
                'training', 'course', 'certification', 'learning', 'skill development',
                'workshop', 'seminar', 'academy', 'education', 'upskilling',
                'certification exam', 'learning path', 'curriculum'
            ],
            'onboarding': [
                'new hire', 'onboarding', 'orientation', 'first day', 'joining',
                'induction', 'welcome', 'setup', 'account creation', 'badge',
                'id card', 'access card', 'new employee'
            ],
            'transport': [
                'cab', 'taxi', 'transport', 'shuttle', 'bus', 'pickup', 'drop',
                'booking', 'travel', 'commute', 'vehicle', 'driver', 'route'
            ],
            'hospitality': [
                'food', 'cafeteria', 'canteen', 'meal', 'lunch', 'breakfast',
                'dinner', 'catering', 'event', 'meeting room', 'conference room',
                'guest', 'visitor', 'hospitality', 'refreshments', 'room booking',
                'book room', 'reserve room'
            ]
        }
        
        # Finance keywords for cross-agent scenarios
        self.finance_keywords = [
            'reimbursement', 'expense', 'claim', 'invoice', 'payment', 'finance',
            'accounting', 'bill', 'receipt', 'refund', 'cost', 'budget'
        ]
        
        # Agent descriptions for AI context
        self.agent_descriptions = {
            'hr': 'HR Support - handles payroll, leave policies, benefits, performance reviews, employee policies',
            'hardware_it': 'Hardware IT Support - handles laptop/desktop issues, hardware troubleshooting, equipment requests',
            'software_it': 'Software IT Support - handles application issues, software installation, licensing, VPN, email problems',
            'academy': 'Academy Support - handles training programs, certifications, learning paths, skill development',
            'onboarding': 'Onboarding Support - handles new hire setup, orientation, first day processes, documentation',
            'transport': 'Transport Support - handles cab booking, shuttle schedules, transport policies, commute assistance',
            'hospitality': 'Hospitality Support - handles food services, meeting room booking, events, guest services',
            'finance': 'Finance Support - handles reimbursements, expense claims, invoices, payments (currently unavailable)'
        }
    
    def analyze_context(self, message: str) -> Dict:
        """
        Analyze user message to determine context and appropriate agent
        Uses Vertex AI if available, falls back to keyword matching
        """
        if self.use_ai and self.ai_model:
            return self._analyze_with_ai(message)
        else:
            return self._analyze_with_keywords(message)
    
    def _analyze_with_ai(self, message: str) -> Dict:
        """
        Use Vertex AI (Gemini) to analyze context and determine agent
        """
        try:
            # Create prompt for agent classification
            prompt = f"""
You are an intelligent routing system for a corporate support chatbot. Analyze the user's message and determine which support agent should handle it.

Available Agents:
{chr(10).join([f"- {agent}: {desc}" for agent, desc in self.agent_descriptions.items()])}

User Message: "{message}"

Respond with ONLY a JSON object in this exact format:
{{
    "agent_type": "agent_name",
    "confidence": 0.95,
    "reasoning": "Brief explanation of why this agent was chosen",
    "context": "agent_name_query"
}}

Rules:
1. Choose the most appropriate agent based on the message content
2. Confidence should be 0.0-1.0 (1.0 = completely certain)
3. If unsure or message doesn't fit any agent, use "unknown" with low confidence
4. For finance/reimbursement queries, always use "finance" agent
5. Context should be agent_type + "_query" (e.g., "hr_query")
"""

            # Generate response
            response = self.ai_model.generate_content(prompt)
            response_text = response.text.strip()
            
            # Parse JSON response
            try:
                # Extract JSON from response (in case there's extra text)
                start_idx = response_text.find('{')
                end_idx = response_text.rfind('}') + 1
                json_str = response_text[start_idx:end_idx]
                
                result = json.loads(json_str)
                
                # Validate and format response
                agent_type = result.get('agent_type', 'unknown')
                confidence = float(result.get('confidence', 0.5))
                reasoning = result.get('reasoning', 'AI analysis')
                context = result.get('context', f'{agent_type}_query')
                
                return {
                    'context': context,
                    'agent_type': agent_type,
                    'confidence': confidence,
                    'reasoning': reasoning,
                    'method': 'vertex_ai'
                }
                
            except (json.JSONDecodeError, KeyError, ValueError) as e:
                logger.warning(f"Failed to parse AI response: {e}, falling back to keywords")
                return self._analyze_with_keywords(message)
                
        except Exception as e:
            logger.error(f"Vertex AI analysis failed: {e}, falling back to keywords")
            return self._analyze_with_keywords(message)
    
    def _analyze_with_keywords(self, message: str) -> Dict:
        """
        Fallback keyword-based analysis
        """
        message_lower = message.lower()
        
        # Check for finance context first (cross-agent scenario)
        if self._contains_keywords(message_lower, self.finance_keywords):
            return {
                'context': 'finance_query',
                'agent_type': 'finance',
                'confidence': 0.9,
                'reasoning': 'Finance keywords detected',
                'method': 'keyword_matching'
            }
        
        # Check each agent's keywords
        best_match = None
        highest_score = 0
        
        for agent_type, keywords in self.agent_keywords.items():
            score = self._calculate_match_score(message_lower, keywords)
            if score > highest_score:
                highest_score = score
                best_match = agent_type
        
        # Determine confidence based on score
        if highest_score >= 0.7:
            confidence = 0.9
        elif highest_score >= 0.4:
            confidence = 0.7
        elif highest_score > 0:
            confidence = 0.5
        else:
            confidence = 0.0
            best_match = 'unknown'
        
        return {
            'context': f'{best_match}_query' if best_match != 'unknown' else 'unknown_context',
            'agent_type': best_match,
            'confidence': confidence,
            'reasoning': f'Keyword matching (score: {highest_score:.2f})',
            'method': 'keyword_matching'
        }
    
    def _contains_keywords(self, message: str, keywords: List[str]) -> bool:
        """Check if message contains any of the keywords"""
        for keyword in keywords:
            if keyword in message:
                return True
        return False
    
    def _calculate_match_score(self, message: str, keywords: List[str]) -> float:
        """Calculate matching score based on keyword presence"""
        matches = 0
        total_keywords = len(keywords)
        
        for keyword in keywords:
            if keyword in message:
                matches += 1
        
        return matches / total_keywords if total_keywords > 0 else 0
    
    def _get_matching_keywords(self, message: str, keywords: List[str]) -> List[str]:
        """Get list of keywords that match in the message"""
        return [keyword for keyword in keywords if keyword in message]