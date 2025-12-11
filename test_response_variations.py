#!/usr/bin/env python3
"""
Test script to demonstrate response variations in agents
"""

from agents.hr_agent import HRAgent
from agents.transport_agent import TransportAgent
from agents.hardware_it_agent import HardwareITAgent
from agents.academy_agent import AcademyAgent
from agents.hospitality_agent import HospitalityAgent
from agents.onboarding_agent import OnboardingAgent
from agents.software_it_agent import SoftwareITAgent

def test_agent_variations():
    print("🤖 Testing Agent Response Variations")
    print("=" * 60)
    
    # Test HR Agent
    print("\n👥 HR Agent - Leave Policy Query:")
    hr_agent = HRAgent()
    for i in range(3):
        response = hr_agent.process_message("What is the leave policy?", "hr_query")
        print(f"{i+1}. {response[:100]}...")
    
    # Test Transport Agent
    print("\n🚗 Transport Agent - Cab Booking Query:")
    transport_agent = TransportAgent()
    for i in range(3):
        response = transport_agent.process_message("How to book cab?", "transport_query")
        print(f"{i+1}. {response[:100]}...")
    
    # Test Hardware IT Agent
    print("\n💻 Hardware IT Agent - Laptop Issue:")
    hardware_agent = HardwareITAgent()
    for i in range(3):
        response = hardware_agent.process_message("My laptop is slow", "hardware_query")
        print(f"{i+1}. {response[:100]}...")
    
    # Test Academy Agent
    print("\n🎓 Academy Agent - Training Query:")
    academy_agent = AcademyAgent()
    for i in range(3):
        response = academy_agent.process_message("What training programs are available?", "academy_query")
        print(f"{i+1}. {response[:100]}...")
    
    # Test Hospitality Agent (the one that was repetitive)
    print("\n🍽️ Hospitality Agent - Food Service Query:")
    hospitality_agent = HospitalityAgent()
    for i in range(3):
        response = hospitality_agent.process_message("book lunch", "hospitality_query")
        print(f"{i+1}. {response[:100]}...")
    
    # Test Onboarding Agent
    print("\n🚀 Onboarding Agent - First Day Query:")
    onboarding_agent = OnboardingAgent()
    for i in range(3):
        response = onboarding_agent.process_message("What should I bring on first day?", "onboarding_query")
        print(f"{i+1}. {response[:100]}...")
    
    # Test Software IT Agent
    print("\n📱 Software IT Agent - Installation Query:")
    software_agent = SoftwareITAgent()
    for i in range(3):
        response = software_agent.process_message("How to install Office?", "software_query")
        print(f"{i+1}. {response[:100]}...")

def test_specific_repetitive_case():
    """Test the specific case shown in the screenshot"""
    print("\n" + "=" * 60)
    print("🔍 Testing Specific Repetitive Case (book lunch vs veg lunch)")
    print("=" * 60)
    
    hospitality_agent = HospitalityAgent()
    
    print("\n📝 Query: 'book lunch'")
    for i in range(3):
        response = hospitality_agent.process_message("book lunch", "hospitality_query")
        print(f"{i+1}. {response}")
    
    print("\n📝 Query: 'veg lunch'")
    for i in range(3):
        response = hospitality_agent.process_message("veg lunch", "hospitality_query")
        print(f"{i+1}. {response}")

if __name__ == "__main__":
    test_agent_variations()
    test_specific_repetitive_case()