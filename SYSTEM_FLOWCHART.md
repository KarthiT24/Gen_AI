# 🔄 Multi-Agent Chatbot System Flowchart

## 📊 System Architecture Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           🌐 USER INTERFACE (SPA)                               │
│  ┌─────────────────────────┐    ┌─────────────────────────────────────────────┐ │
│  │     💬 Chat Window      │    │    🖥️ Terminal Execution Panel            │ │
│  │                         │    │                                             │ │
│  │ • User Input            │    │ • Real-time Processing Logs                │ │
│  │ • Agent Responses       │    │ • Analysis Method Display                   │ │
│  │ • Agent Indicators      │    │ • Confidence Scores                         │ │
│  │ • Loading States        │    │ • Agent Switching Info                      │ │
│  └─────────────────────────┘    └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          🚀 FLASK API LAYER                                     │
│                                                                                 │
│  POST /chat ──► Input Validation ──► Process Request ──► Return Response       │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                      🧠 CONTEXT ANALYSIS ENGINE                                 │
│                                                                                 │
│  ┌─────────────────────┐              ┌─────────────────────┐                  │
│  │   🤖 AI Analysis    │              │  🔤 Keyword Fallback │                  │
│  │                     │              │                     │                  │
│  │ • Gemini 2.5 Flash │    OR        │ • Pattern Matching  │                  │
│  │ • API Key Auth      │              │ • Score Calculation │                  │
│  │ • Natural Language  │              │ • Confidence Rating │                  │
│  │ • 90-95% Accuracy   │              │ • 70-80% Accuracy   │                  │
│  └─────────────────────┘              └─────────────────────┘                  │
│                                                                                 │
│  Output: { agent_type, confidence, reasoning, method }                         │
└─────────────────────────────────────────────────────────────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                       🎯 AGENT ORCHESTRATOR                                     │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        Agent Selection Logic                            │   │
│  │                                                                         │   │
│  │  Unknown Context? ──► System Response                                   │   │
│  │       │                                                                 │   │
│  │       ▼                                                                 │   │
│  │  Finance Query? ──► Finance Agent (Placeholder)                        │   │
│  │       │                                                                 │   │
│  │       ▼                                                                 │   │
│  │  Valid Agent? ──► Route to Specialized Agent                           │   │
│  │       │                                                                 │   │
│  │       ▼                                                                 │   │
│  │  Agent Switch? ──► Update Current Agent                                 │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                    🏢 SPECIALIZED AGENTS (7 Agents)                             │
│                                                                                 │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐              │
│  │👥 HR Agent  │ │💻 Hardware  │ │📱 Software  │ │🎓 Academy   │              │
│  │             │ │   IT Agent  │ │   IT Agent  │ │   Agent     │              │
│  │• Payroll    │ │• Laptops    │ │• Apps       │ │• Training   │              │
│  │• Leave      │ │• Hardware   │ │• Licenses   │ │• Certs      │              │
│  │• Benefits   │ │• Repairs    │ │• Install    │ │• Learning   │              │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘              │
│                                                                                 │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐                              │
│  │🚀 Onboard   │ │🚗 Transport │ │🍽️ Hospital  │                              │
│  │   Agent     │ │   Agent     │ │   Agent     │                              │
│  │• New Hire   │ │• Cab Book   │ │• Food       │                              │
│  │• Setup      │ │• Shuttles   │ │• Meetings   │                              │
│  │• Docs       │ │• Routes     │ │• Events     │                              │
│  └─────────────┘ └─────────────┘ └─────────────┘                              │
└─────────────────────────────────────────────────────────────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        📚 KNOWLEDGE BASE                                        │
│                                                                                 │
│  Each Agent Contains:                                                           │
│  • Domain-specific Information                                                  │
│  • Response Templates                                                           │
│  • Contact Information                                                          │
│  • Procedures & Policies                                                        │
│  • Common Solutions                                                             │
└─────────────────────────────────────────────────────────────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         📤 RESPONSE GENERATION                                  │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        Response Package                                 │   │
│  │                                                                         │   │
│  │  • Generated Response Text                                              │   │
│  │  • Agent Information                                                    │   │
│  │  • Processing Time                                                      │   │
│  │  • Analysis Method                                                      │   │
│  │  • Confidence Score                                                     │   │
│  │  • Reasoning Details                                                    │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          🔄 UI UPDATE CYCLE                                     │
│                                                                                 │
│  Chat Window Updates:                    Terminal Panel Updates:                │
│  • Display bot response                  • Show analysis method                 │
│  • Show agent indicator                  • Display confidence score             │
│  • Add message to history                • Log processing time                  │
│  • Reset input field                     • Show agent switching                 │
│                                         • Add colored status logs              │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🔀 Decision Flow Diagram

```
                              📝 User Input
                                    │
                                    ▼
                          🔍 Load Environment Variables
                                    │
                                    ▼
                            🤔 API Key Available?
                                    │
                        ┌───────────┴───────────┐
                        │                       │
                       YES                     NO
                        │                       │
                        ▼                       ▼
              🤖 Use Gemini AI            🔤 Use Keyword Matching
              • gemini-2.5-flash          • Pattern matching
              • 90-95% accuracy           • 70-80% accuracy
              • Detailed reasoning        • Basic scoring
                        │                       │
                        └───────────┬───────────┘
                                    │
                                    ▼
                          📊 Analyze Context & Confidence
                                    │
                        ┌───────────┴───────────┐
                        │                       │
                 Confidence < 50%        Confidence ≥ 50%
                        │                       │
                        ▼                       ▼
                🤷 Unknown Context        ✅ Valid Agent Found
                • System response         • Route to agent
                • Helpful guidance        • Process query
                        │                       │
                        └───────────┬───────────┘
                                    │
                                    ▼
                            🔄 Check Agent Switch
                                    │
                        ┌───────────┴───────────┐
                        │                       │
                 Same Agent              Different Agent
                        │                       │
                        ▼                       ▼
                📝 Continue Context      🔄 Switch Agent Context
                • Same conversation      • Update current agent
                • Maintain flow          • Log switch event
                        │                       │
                        └───────────┬───────────┘
                                    │
                                    ▼
                          🎯 Generate Response
                                    │
                                    ▼
                          📤 Return to User Interface
```

## 🏗️ Component Interaction Diagram

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Flask API     │    │ Context Analyzer│
│   (HTML/JS)     │    │   (Python)      │    │   (AI/Keywords) │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │ POST /chat           │                       │
         ├──────────────────────►│                       │
         │                       │ analyze_context()     │
         │                       ├──────────────────────►│
         │                       │                       │
         │                       │ ◄──────────────────────┤
         │                       │ {agent, confidence}   │
         │                       │                       │
         │                       ▼                       │
         │              ┌─────────────────┐              │
         │              │ Agent           │              │
         │              │ Orchestrator    │              │
         │              └─────────────────┘              │
         │                       │                       │
         │                       ▼                       │
         │              ┌─────────────────┐              │
         │              │ Specialized     │              │
         │              │ Agent           │              │
         │              │ (HR/IT/etc)     │              │
         │              └─────────────────┘              │
         │                       │                       │
         │ JSON Response         │                       │
         │ ◄──────────────────────┤                       │
         │                       │                       │
         ▼                       │                       │
┌─────────────────┐              │                       │
│ Update UI       │              │                       │
│ • Chat Window   │              │                       │
│ • Terminal Panel│              │                       │
└─────────────────┘              │                       │
```

## 🎯 Agent Selection Matrix

```
┌─────────────────┬─────────────────┬─────────────────┬─────────────────┐
│   User Query    │  AI Analysis    │ Keyword Match   │ Selected Agent  │
├─────────────────┼─────────────────┼─────────────────┼─────────────────┤
│ "Book cab"      │ Transport (95%) │ Transport (50%) │ 🚗 Transport    │
│ "Leave policy"  │ HR (90%)        │ HR (60%)        │ 👥 HR           │
│ "Laptop broken" │ Hardware (92%)  │ Hardware (70%)  │ 💻 Hardware IT  │
│ "Install Office"│ Software (88%)  │ Software (65%)  │ 📱 Software IT  │
│ "Python course" │ Academy (94%)   │ Academy (55%)   │ 🎓 Academy      │
│ "First day"     │ Onboarding(96%) │ Onboarding(80%) │ 🚀 Onboarding   │
│ "Meeting room"  │ Hospitality(91%)│ Hospitality(45%)│ 🍽️ Hospitality  │
│ "Reimbursement" │ Finance (98%)   │ Finance (90%)   │ 💰 Finance      │
│ "Weather today" │ Unknown (5%)    │ Unknown (0%)    │ ❓ System       │
└─────────────────┴─────────────────┴─────────────────┴─────────────────┘
```

## 🔧 Configuration Flow

```
                    🚀 Application Startup
                            │
                            ▼
                  📁 Load .env Configuration
                            │
                ┌───────────┴───────────┐
                │                       │
         VERTEX_AI_API_KEY         GOOGLE_CLOUD_PROJECT
              Present?                  Present?
                │                       │
                ▼                       ▼
        🤖 Initialize Gemini      🏢 Initialize Vertex AI
        • API Key Auth            • Service Account Auth
        • google-generativeai     • vertexai library
        • Model: gemini-2.5-flash • Model: gemini-1.5-flash
                │                       │
                └───────────┬───────────┘
                            │
                            ▼
                    ✅ AI Ready / ❌ Fallback Mode
                            │
                            ▼
                  🏗️ Initialize Agent System
                            │
                            ▼
                    🌐 Start Flask Server
                            │
                            ▼
                  📱 Ready for User Queries
```

## 📊 Performance Metrics Flow

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ Query Received  │    │ Processing      │    │ Response Sent   │
│                 │    │                 │    │                 │
│ • Timestamp     │───►│ • Context Time  │───►│ • Total Time    │
│ • User Message  │    │ • Agent Time    │    │ • Confidence    │
│ • Session Info  │    │ • Response Time │    │ • Method Used   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ Terminal Log    │    │ Performance     │    │ UI Update       │
│                 │    │ Tracking        │    │                 │
│ • Method Used   │    │ • Response Time │    │ • Chat Window   │
│ • Agent Switch  │    │ • Accuracy Rate │    │ • Terminal Panel│
│ • Confidence    │    │ • Error Rate    │    │ • Status Logs   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

---

## 🎨 Visual Representation Guide

To create an actual flowchart image from this, you can use tools like:

1. **Draw.io (diagrams.net)** - Free online diagramming tool
2. **Lucidchart** - Professional diagramming software
3. **Miro** - Collaborative whiteboard platform
4. **Visio** - Microsoft diagramming tool
5. **PlantUML** - Text-based diagram generator

### 🔄 Key Visual Elements to Include:

- **🌐 User Interface**: Chat window + Terminal panel
- **🧠 AI Brain**: Gemini model with decision logic
- **🎯 Agent Hub**: 7 specialized agents in a circle
- **🔄 Flow Arrows**: Show data movement and decisions
- **📊 Decision Diamonds**: For conditional logic
- **🎨 Color Coding**: Different colors for each component type

This flowchart provides a comprehensive visual explanation of how your Multi-Agent Chatbot system works, from user input to final response! 🚀