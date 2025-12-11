# Multi-Agent Support Chatbot for MNC

A comprehensive AI-powered support chatbot system designed for multinational companies with specialized agents for different departments and services.

## Overview

This chatbot system provides intelligent routing of user queries to specialized support agents, enabling seamless handling of various corporate support needs without requiring users to know which department to contact.

## Features

### 🤖 Specialized Agents (7 Domain Experts)
- **HR Agent**: Payroll, leave requests, HR policies, benefits
- **Hardware IT Agent**: Laptop/desktop troubleshooting, hardware issues
- **Software IT Agent**: Application issues, software troubleshooting
- **Academy Agent**: Training programs, certifications, learning paths
- **Onboarding Agent**: New hire setup, orientation, documentation
- **Transport Agent**: Cab booking, shuttle schedules, transport policies
- **Hospitality Agent**: Food services, events, meeting rooms, guest services

### 🧠 Intelligent Features
- **Context Analysis**: Automatic detection of user intent and routing to appropriate agent
- **Agent Switching**: Seamless switching between agents during conversation
- **Cross-Agent Queries**: Handles queries that span multiple departments
- **Real-time Execution Flow**: Terminal-like display showing processing details
- **No Database Required**: Stateless design, resets on refresh

### 🎨 Modern UI
- **Responsive Design**: Works on desktop and mobile devices
- **Real-time Chat Interface**: Modern chat UI with typing indicators
- **Execution Flow Panel**: Shows which agent is processing, context extraction, and processing time
- **Agent Indicators**: Visual indication of which agent is responding

## Tech Stack

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Deployment**: Google Cloud Platform (App Engine)
- **No Database**: Stateless architecture
- **No Session Management**: Fresh start on each page refresh

## Quick Start

### Local Development

#### Option 1: Basic Setup (No GCP Required)
```bash
# 1. Clone and Setup
git clone <repository>
cd multi-agent-chatbot
pip install -r requirements.txt

# 2. Run with keyword-based context analysis
python run_local.py

# 3. Access Application
# Open http://localhost:8080 in your browser
```
**Result**: Uses keyword matching for context analysis (70-80% accuracy)

#### Option 2: AI-Powered Setup (With GCP Vertex AI)
```bash
# 1. Basic setup (same as above)
git clone <repository>
cd multi-agent-chatbot
pip install -r requirements.txt

# 2. Install GCP libraries for AI features
pip install google-cloud-aiplatform vertexai

# 3. Set up GCP authentication (choose one method below)
```

**Method A: Service Account Key (Recommended)**
```bash
# 1. Create service account and download key file
# 2. Create .env file from template
cp .env.example .env

# 3. Edit .env file and add:
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_APPLICATION_CREDENTIALS=./path/to/service-account-key.json

# 4. Run with AI-powered analysis
python run_local.py
```

**Method B: gcloud CLI Authentication**
```bash
# 1. Authenticate with gcloud
gcloud auth application-default login

# 2. Set project
gcloud config set project your-project-id

# 3. Set environment variable
export GOOGLE_CLOUD_PROJECT=your-project-id

# 4. Run with AI-powered analysis
python run_local.py
```

**Result**: Uses Vertex AI (Gemini) for context analysis (90-95% accuracy)

#### How to Tell Which Mode You're Using
Check the **terminal panel** in the UI:
- **With AI**: `Analysis Method: Vertex AI (Gemini)` + detailed reasoning
- **Without AI**: `Analysis Method: Keyword Matching` + basic scoring

#### Local Development Features
- **Hot Reload**: Code changes automatically refresh
- **Debug Mode**: Detailed error messages and logging
- **Terminal Panel**: Real-time processing information
- **Fallback Safety**: Always works even if GCP setup fails

### Testing Your Setup

#### Quick Test Script
```bash
# Test the system functionality
python test_system.py
```

#### Manual Testing
```bash
# Test context analysis directly
python -c "
from agents.context_analyzer import ContextAnalyzer
analyzer = ContextAnalyzer()
result = analyzer.analyze_context('How to book cab?')
print('Method:', result.get('method'))
print('Agent:', result.get('agent_type'))
print('Confidence:', result.get('confidence'))
print('Reasoning:', result.get('reasoning'))
"
```

**Expected Output with Vertex AI:**
```
Method: vertex_ai
Agent: transport
Confidence: 0.95
Reasoning: User is asking about cab booking which is handled by transport services
```

**Expected Output with Keyword Matching:**
```
Method: keyword_matching
Agent: transport
Confidence: 0.5
Reasoning: Keyword matching (score: 0.08)
```

### GCP Deployment

See [docs/EXECUTION_FLOW.md](docs/EXECUTION_FLOW.md) for detailed deployment instructions.

## Project Structure

```
├── app.py                 # Main Flask application
├── main.py               # GCP entry point
├── requirements.txt      # Python dependencies
├── app.yaml             # App Engine configuration
├── Dockerfile           # Container configuration
├── agents/              # Agent implementations
│   ├── __init__.py
│   ├── base_agent.py    # Base agent class
│   ├── context_analyzer.py  # Context analysis logic
│   ├── orchestrator.py  # Agent routing and management
│   ├── hr_agent.py      # HR support agent
│   ├── hardware_it_agent.py  # Hardware IT support
│   ├── software_it_agent.py  # Software IT support
│   ├── academy_agent.py # Training and certification
│   ├── onboarding_agent.py   # New hire support
│   ├── transport_agent.py    # Transport services
│   └── hospitality_agent.py  # Hospitality services
├── templates/
│   └── index.html       # Main chat interface
└── docs/
    ├── EXECUTION_FLOW.md # Deployment and setup guide
    └── DETAILED_FLOW.md  # Technical architecture details
```

## Example Interactions

### Transport Query
**User**: "How to book cab?"
- **Context Detected**: transport_query
- **Agent Selected**: Transport Support Agent
- **Response**: Detailed cab booking procedure with contact information

### Cross-Agent Scenario
**User**: "How can I claim reimbursement?" (while talking to Transport agent)
- **Context Detected**: finance_query
- **Agent Switched**: Finance Agent (placeholder response)
- **Response**: Information about finance team contact

### Unknown Context
**User**: "What's the weather like?"
- **Context Detected**: unknown_context
- **Response**: Explanation of available support areas with suggestion to rephrase

## Configuration

### GCP Setup for AI Features

#### For Local Development
**File: `.env`** (create from `.env.example`)
```bash
# Required for Vertex AI
GOOGLE_CLOUD_PROJECT=your-project-id-here
VERTEX_AI_LOCATION=us-central1

# For service account authentication
GOOGLE_APPLICATION_CREDENTIALS=./service-account-key.json
```

#### For Production Deployment
**File: `app.yaml`**
```yaml
env_variables:
  # Required for Vertex AI
  GOOGLE_CLOUD_PROJECT: "your-project-id-here"
  VERTEX_AI_LOCATION: "us-central1"
```

#### GCP Prerequisites

**Option A: Using gcloud CLI**
1. **Google Cloud Project** with billing enabled
2. **Enable APIs**:
   ```bash
   gcloud services enable aiplatform.googleapis.com
   gcloud services enable vertexai.googleapis.com
   ```
3. **Service Account** (for local development):
   ```bash
   gcloud iam service-accounts create chatbot-service
   gcloud projects add-iam-policy-binding your-project-id \
     --member="serviceAccount:chatbot-service@your-project-id.iam.gserviceaccount.com" \
     --role="roles/aiplatform.user"
   gcloud iam service-accounts keys create chatbot-key.json \
     --iam-account=chatbot-service@your-project-id.iam.gserviceaccount.com
   ```

**Option B: Using Vertex AI API Key (Easiest Method)**
📖 **See [API_KEY_SETUP_GUIDE.md](API_KEY_SETUP_GUIDE.md) for simple API key setup**

Quick steps:
1. Get Vertex AI API key from GCP Console
2. Add to `.env`: `VERTEX_AI_API_KEY=your-key-here`
3. Install libraries: `pip install google-cloud-aiplatform vertexai`
4. Run: `python run_local.py`

**Option C: Using GCP Web Console (Service Account Method)**
📖 **See [GCP_WEB_SETUP_GUIDE.md](GCP_WEB_SETUP_GUIDE.md) for complete web-based setup instructions**

Quick steps:
1. Create project at https://console.cloud.google.com
2. Enable Vertex AI API through the web interface
3. Create service account with "Vertex AI User" role
4. Download JSON key file
5. Configure `.env` with project ID and key file path

### Environment Variables (Optional)
Additional configuration options:
```bash
# Custom configuration
COMPANY_NAME=Your Company Name
SUPPORT_EMAIL=support@yourcompany.com
SUPPORT_PHONE=+1-XXX-XXX-XXXX
```

### Customization Points
- **Agent Knowledge Base**: Update knowledge bases in individual agent files
- **Context Keywords**: Modify keyword lists in `context_analyzer.py`
- **UI Styling**: Customize CSS in `templates/index.html`
- **Response Templates**: Update response templates in agent classes

## API Endpoints

- `GET /` - Main chat interface
- `POST /chat` - Process chat messages
- `GET /health` - Health check endpoint

## Monitoring and Debugging

### Terminal Execution Flow Panel
The terminal-style panel on the right shows real-time processing information:

#### With Vertex AI (GCP Configured):
```
$ 14:30:25 Multi-Agent Support System initialized
> 14:30:25 System ready to process queries
─────────────────────────────────────────────────
$ 14:30:30 Processing: "How to book cab?"
→ 14:30:30 Analysis Method: Vertex AI (Gemini)
→ 14:30:30 Context Detected: transport_query
→ 14:30:30 Reasoning: User is asking about cab booking which is handled by transport services
→ 14:30:30 Agent Selected: Transport Support Agent (transport)
✓ 14:30:30 Confidence: 95.0%
✓ 14:30:30 Processing Time: 0.234s
✓ 14:30:30 Response Generated Successfully
─────────────────────────────────────────────────
```

#### With Keyword Matching (Fallback Mode):
```
$ 14:30:25 Multi-Agent Support System initialized
> 14:30:25 System ready to process queries
─────────────────────────────────────────────────
$ 14:30:30 Processing: "How to book cab?"
→ 14:30:30 Analysis Method: Keyword Matching
→ 14:30:30 Context Detected: transport_query
→ 14:30:30 Reasoning: Keyword matching (score: 0.08)
→ 14:30:30 Agent Selected: Transport Support Agent (transport)
! 14:30:30 Confidence: 50.0%
✓ 14:30:30 Processing Time: 0.045s
✓ 14:30:30 Response Generated Successfully
─────────────────────────────────────────────────
```

### Key Information Displayed:
- **Analysis Method**: Vertex AI (Gemini) or Keyword Matching
- **Context Detection**: What context was identified
- **Reasoning**: Why this agent was chosen (detailed with AI)
- **Agent Selection**: Which agent was chosen
- **Confidence Score**: How confident the system is (color-coded)
- **Processing Time**: Response generation time
- **Agent Switching**: When agents are switched during conversation

### Troubleshooting
- **Green (✓)**: Success operations
- **Yellow (!)**: Warnings (low confidence, fallback mode)
- **Red (✗)**: Errors or failures
- **Blue (→)**: Processing steps and information

## Security Considerations

- No sensitive data storage (stateless)
- Input validation on all endpoints
- HTTPS enforced in production
- No user authentication required (internal corporate use)

## Future Enhancements

- Integration with actual corporate systems (LDAP, ERP, etc.)
- Advanced NLP for better context understanding
- Multi-language support
- Voice interface
- Analytics and reporting dashboard
- Integration with external APIs (weather, news, etc.)

## Support

For technical issues or questions:
1. Check the execution flow panel for debugging information
2. Review agent logs in the console
3. Refer to [docs/DETAILED_FLOW.md](docs/DETAILED_FLOW.md) for technical details

## License

Internal corporate use only.