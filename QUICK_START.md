# 🚀 Quick Start Guide

## Immediate Setup (5 minutes)

### 1. Basic Setup (Works without GCP)
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application (uses keyword matching)
python run_local.py

# Open browser
# Navigate to: http://localhost:8080
```

### 2. AI-Powered Setup (Recommended)

**Option A: API Key Setup (Easiest - 2 minutes)**
1. Get Vertex AI API key from GCP Console
2. Add to `.env`: `VERTEX_AI_API_KEY=your-key-here`
3. Install: `pip install google-cloud-aiplatform vertexai`
4. Run: `python run_local.py`

**See [API_KEY_SETUP_GUIDE.md](API_KEY_SETUP_GUIDE.md) for detailed API key setup.**

**Option B: Service Account Setup (More Secure)**
1. Follow **[GCP_WEB_SETUP_GUIDE.md](GCP_WEB_SETUP_GUIDE.md)** for complete web-based setup
2. Create `.env` file with your project ID and key file path
3. Run: `python run_local.py`

**Option C: CLI Setup (if you have gcloud CLI)**
```bash
# 1. Set up GCP project and get project ID
# 2. Create .env file from .env.example
# 3. Add your project ID to .env:
echo "GOOGLE_CLOUD_PROJECT=your-project-id" > .env

# 4. Run with AI context analysis
python run_local.py
```

### 2. Test the System
```bash
# Run automated tests
python test_system.py
```

### 3. Try Sample Queries
- **Transport**: "How to book cab?"
- **HR**: "What is leave policy?"
- **IT Hardware**: "My laptop screen is black"
- **IT Software**: "Cannot install Office"
- **Academy**: "Python certification training"
- **Onboarding**: "First day documents needed"
- **Hospitality**: "Book meeting room for 10 people"
- **Cross-Agent**: "How to claim reimbursement?"

## GCP Deployment (10 minutes)

### Prerequisites
```bash
# Install Google Cloud SDK
# https://cloud.google.com/sdk/docs/install

# Set up project
gcloud config set project YOUR_PROJECT_ID
gcloud auth login
```

### Deploy to App Engine
```bash
# Enable required APIs
gcloud services enable appengine.googleapis.com

# Initialize App Engine (first time only)
gcloud app create --region=us-central

# Deploy
gcloud app deploy

# Open deployed app
gcloud app browse
```

### Alternative: Deploy to Cloud Run
```bash
# Use deployment script
python deploy.py
# Choose option 2 (Cloud Run)
```

## Customization (15 minutes)

### Update Company Information
Edit agent files in `agents/` folder:
- Replace phone numbers: `+91-XXXX-XXXX-XX`
- Update email addresses: `@company.com`
- Modify policies and procedures
- Add company-specific information

### Add New Keywords
Edit `agents/context_analyzer.py`:
```python
'your_agent': [
    'keyword1', 'keyword2', 'keyword3'
]
```

### Customize UI
Edit `templates/index.html`:
- Update company name and branding
- Modify colors and styling
- Add company logo

## Monitoring & Maintenance

### Check Application Health
```bash
# Local
curl http://localhost:8080/health

# Production
curl https://your-app.appspot.com/health
```

### View Logs
```bash
# App Engine
gcloud app logs tail -s default

# Cloud Run
gcloud run services logs read chatbot-service --region=us-central1
```

### Update Deployment
```bash
# Make changes to code
# Then redeploy
gcloud app deploy
```

## Troubleshooting

### Common Issues

**Issue**: Import errors
**Solution**: 
```bash
pip install -r requirements.txt
```

**Issue**: Port already in use
**Solution**: 
```bash
# Kill process on port 8080
# Windows: netstat -ano | findstr :8080
# Linux/Mac: lsof -ti:8080 | xargs kill
```

**Issue**: GCP deployment fails
**Solution**: 
```bash
# Check project is set
gcloud config get-value project

# Check authentication
gcloud auth list
```

**Issue**: Agent not responding correctly
**Solution**: 
- Check keywords in `context_analyzer.py`
- Verify agent logic in respective agent file
- Run `python test_system.py` to debug

### Getting Help

1. **Check execution flow panel** in the UI for debugging info
2. **Review logs** for error messages
3. **Run test script** to identify issues
4. **Check documentation** in `docs/` folder

## Next Steps

1. **Customize** agent responses for your organization
2. **Add integrations** with existing corporate systems
3. **Set up monitoring** and alerts
4. **Train users** on available features
5. **Collect feedback** for improvements

## Success Checklist

- [ ] Application runs locally
- [ ] All 7 agents respond correctly
- [ ] Agent switching works
- [ ] UI is responsive
- [ ] Deployed to GCP successfully
- [ ] Health check passes
- [ ] Company information updated
- [ ] Users can access the system

🎉 **Congratulations!** Your Multi-Agent Support Chatbot is ready to serve your organization!