"""
Multi-Agent Support Chatbot for MNC
Main Flask application with agent orchestration
"""

from flask import Flask, render_template, request, jsonify
import json
import logging
from datetime import datetime
from agents.orchestrator import AgentOrchestrator
from agents.context_analyzer import ContextAnalyzer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Initialize components
context_analyzer = ContextAnalyzer()
orchestrator = AgentOrchestrator()

@app.route('/')
def index():
    """Main chat interface"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages and route to appropriate agents"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'error': 'Empty message',
                'status': 'error'
            }), 400
        
        # Analyze context and determine agent
        context_result = context_analyzer.analyze_context(user_message)
        
        # Get response from orchestrator
        response_data = orchestrator.process_request(
            message=user_message,
            context=context_result,
            agent_type=context_result['agent_type'],
            confidence=context_result['confidence']
        )
        
        # Add execution flow info
        execution_flow = {
            'timestamp': datetime.now().isoformat(),
            'user_message': user_message,
            'detected_context': context_result['context'],
            'selected_agent': context_result['agent_type'],
            'confidence_score': context_result['confidence'],
            'processing_time': response_data.get('processing_time', 0),
            'analysis_method': context_result.get('method', 'unknown'),
            'reasoning': context_result.get('reasoning', 'No reasoning provided')
        }
        
        return jsonify({
            'response': response_data['response'],
            'agent_info': response_data['agent_info'],
            'execution_flow': execution_flow,
            'status': 'success'
        })
        
    except Exception as e:
        logger.error(f"Error processing chat request: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'status': 'error'
        }), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    # For local development
    app.run(debug=True, host='0.0.0.0', port=8080)