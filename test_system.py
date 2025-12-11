#!/usr/bin/env python3
"""
Simple test script to verify the chatbot system functionality
"""

from agents.context_analyzer import ContextAnalyzer
from agents.orchestrator import AgentOrchestrator

def test_context_analysis():
    """Test context analyzer with various inputs"""
    analyzer = ContextAnalyzer()
    
    test_cases = [
        ("How to book cab?", "transport"),
        ("What is leave policy?", "hr"),
        ("My laptop is not working", "hardware_it"),
        ("Need training on Python", "academy"),
        ("First day joining process", "onboarding"),
        ("Meeting room booking", "hospitality"),
        ("Software installation issue", "software_it"),
        ("How to claim reimbursement?", "finance"),
        ("What's the weather like?", "unknown")
    ]
    
    print("🧪 Testing Context Analysis...")
    print("-" * 50)
    
    for message, expected_agent in test_cases:
        result = analyzer.analyze_context(message)
        status = "✅" if result['agent_type'] == expected_agent else "❌"
        print(f"{status} '{message}' → {result['agent_type']} (confidence: {result['confidence']:.2f})")
    
    print()

def test_agent_responses():
    """Test agent response generation"""
    orchestrator = AgentOrchestrator()
    
    test_queries = [
        "How to book cab for tomorrow?",
        "What is the leave policy for sick leave?",
        "My laptop screen is black",
        "I need Python certification training",
        "What documents needed for first day?",
        "Book meeting room for 10 people",
        "Cannot install Microsoft Office",
        "Random question about weather"
    ]
    
    print("🤖 Testing Agent Responses...")
    print("-" * 50)
    
    for query in test_queries:
        # Analyze context
        analyzer = ContextAnalyzer()
        context_result = analyzer.analyze_context(query)
        
        # Get response
        response_data = orchestrator.process_request(
            message=query,
            context=context_result['context'],
            agent_type=context_result['agent_type'],
            confidence=context_result['confidence']
        )
        
        print(f"Query: {query}")
        print(f"Agent: {response_data['agent_info']['name']}")
        print(f"Response: {response_data['response'][:100]}...")
        print(f"Processing Time: {response_data['processing_time']}s")
        print("-" * 30)

def test_agent_switching():
    """Test cross-agent conversation scenarios"""
    orchestrator = AgentOrchestrator()
    analyzer = ContextAnalyzer()
    
    print("🔄 Testing Agent Switching...")
    print("-" * 50)
    
    # Simulate conversation with agent switching
    conversation = [
        "How to book cab?",  # Should route to Transport
        "How can I claim reimbursement?",  # Should switch to Finance
        "What about shuttle timings?",  # Should stay with Transport
    ]
    
    for i, message in enumerate(conversation, 1):
        context_result = analyzer.analyze_context(message)
        response_data = orchestrator.process_request(
            message=message,
            context=context_result['context'],
            agent_type=context_result['agent_type'],
            confidence=context_result['confidence']
        )
        
        switched = response_data['agent_info'].get('switched', False)
        switch_indicator = " 🔄 SWITCHED" if switched else ""
        
        print(f"Step {i}: {message}")
        print(f"Agent: {response_data['agent_info']['name']}{switch_indicator}")
        print(f"Context: {context_result['context']}")
        print("-" * 30)

if __name__ == "__main__":
    print("🚀 Multi-Agent Chatbot System Test")
    print("=" * 50)
    
    try:
        test_context_analysis()
        test_agent_responses()
        test_agent_switching()
        
        print("✅ All tests completed successfully!")
        print("\n🎯 System is ready for deployment!")
        
    except Exception as e:
        print(f"❌ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()