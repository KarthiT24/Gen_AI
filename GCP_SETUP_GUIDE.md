# 🔑 GCP Setup Guide for AI-Powered Context Analysis

This guide shows you exactly where and how to add your GCP credentials to enable Vertex AI-powered context analysis.

## 🎯 Overview

The chatbot now uses **Google Vertex AI (Gemini)** for intelligent context analysis instead of simple keyword matching. This provides much more accurate agent routing and better understanding of user queries.

## 📋 Prerequisites

1. **Google Cloud Project** with billing enabled
2. **Vertex AI API** enabled in your project
3. **Service Account** with appropriate permissions (for local development)

## 🚀 Quick Setup

### Step 1: Create/Configure GCP Project

```bash
# Create new project (optional)
gcloud projects create your-project-id --name="Chatbot Project"

# Set current project
gcloud config set project your-project-id

# Enable required APIs
gcloud services enable aiplatform.googleapis.com
gcloud services enable vertexai.googleapis.com
```

### Step 2: Configure Authentication

#### For App Engine Deployment (Recommended)
**File: `app.yaml`**
```yaml
runtime: python39

env_variables:
  # 🔑 REPLACE THIS with your actual project ID
  GOOGLE_CLOUD_PROJECT: "your-actual-project-id"
  VERTEX_AI_LOCATION: "us-central1"
```

#### For Local Development
**File: `.env`** (create from `.env.example`)
```bash
# 🔑 Your Google Cloud Project ID
GOOGLE_CLOUD_PROJECT=your-actual-project-id

# 🌍 Vertex AI region
VERTEX_AI_LOCATION=us-central1

# 🔐 Service account key (for local development only)
GOOGLE_APPLICATION_CREDENTIALS=path/to/your-service-account-key.json
```

#### For Cloud Run Deployment
**Command line:**
```bash
gcloud run deploy chatbot-service \
  --image gcr.io/your-project-id/chatbot-app \
  --set-env-vars GOOGLE_CLOUD_PROJECT=your-project-id \
  --set-env-vars VERTEX_AI_LOCATION=us-central1 \
  --region us-central1
```

## 🔐 Service Account Setup (Local Development Only)

### Step 1: Create Service Account
```bash
# Create service account
gcloud iam service-accounts create chatbot-service \
  --display-name="Chatbot Service Account"

# Grant necessary permissions
gcloud projects add-iam-policy-binding your-project-id \
  --member="serviceAccount:chatbot-service@your-project-id.iam.gserviceaccount.com" \
  --role="roles/aiplatform.user"
```

### Step 2: Create and Download Key
```bash
# Create key file
gcloud iam service-accounts keys create chatbot-key.json \
  --iam-account=chatbot-service@your-project-id.iam.gserviceaccount.com

# Set environment variable
export GOOGLE_APPLICATION_CREDENTIALS="./chatbot-key.json"
```

## 📁 File Locations Summary

### 🎯 Where to Add Your Project ID:

1. **For App Engine**: `app.yaml` → `env_variables` → `GOOGLE_CLOUD_PROJECT`
2. **For Local Dev**: `.env` → `GOOGLE_CLOUD_PROJECT`
3. **For Cloud Run**: Command line `--set-env-vars`

### 📝 Example Configurations:

#### app.yaml (App Engine)
```yaml
runtime: python39

env_variables:
  GOOGLE_CLOUD_PROJECT: "my-company-chatbot-2024"  # ← Your project ID here
  VERTEX_AI_LOCATION: "us-central1"
```

#### .env (Local Development)
```bash
GOOGLE_CLOUD_PROJECT=my-company-chatbot-2024  # ← Your project ID here
VERTEX_AI_LOCATION=us-central1
GOOGLE_APPLICATION_CREDENTIALS=./service-account-key.json  # ← Your key file path
```

## 🧪 Testing the Setup

### Test Vertex AI Connection
```bash
# Run this to test if Vertex AI is working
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

**Expected Output (with Vertex AI):**
```
Method: vertex_ai
Agent: transport
Confidence: 0.95
Reasoning: User is asking about cab booking which is handled by transport services
```

**Fallback Output (without Vertex AI):**
```
Method: keyword_matching
Agent: transport
Confidence: 0.5
Reasoning: Keyword matching (score: 0.08)
```

## 🔄 Fallback Behavior

**Don't worry!** If Vertex AI is not configured or fails:
- ✅ System automatically falls back to keyword matching
- ✅ All functionality continues to work
- ⚠️ Context analysis will be less accurate but still functional
- 📊 Terminal shows which method is being used

## 💰 Cost Considerations

### Vertex AI Pricing (Gemini 1.5 Flash)
- **Input**: $0.075 per 1M tokens
- **Output**: $0.30 per 1M tokens
- **Typical query**: ~100 tokens input + 50 tokens output
- **Estimated cost**: ~$0.000015 per query (very low!)

### Monthly Estimates
- **100 queries/day**: ~$0.45/month
- **1000 queries/day**: ~$4.50/month
- **10000 queries/day**: ~$45/month

## 🚨 Security Best Practices

### ✅ Do's
- Use environment variables for credentials
- Enable only necessary APIs
- Use least-privilege IAM roles
- Rotate service account keys regularly

### ❌ Don'ts
- Never commit credentials to version control
- Don't use overly broad IAM permissions
- Don't share service account keys
- Don't hardcode project IDs in source code

## 🔧 Troubleshooting

### Issue: "GOOGLE_CLOUD_PROJECT not set"
**Solution:** Add your project ID to the appropriate config file (see above)

### Issue: "Permission denied"
**Solution:** 
```bash
# Check current project
gcloud config get-value project

# Enable Vertex AI API
gcloud services enable aiplatform.googleapis.com
```

### Issue: "Service account key not found"
**Solution:** 
```bash
# Check if file exists
ls -la ./chatbot-key.json

# Recreate key if needed
gcloud iam service-accounts keys create chatbot-key.json \
  --iam-account=chatbot-service@your-project-id.iam.gserviceaccount.com
```

### Issue: "Vertex AI not available in region"
**Solution:** Change `VERTEX_AI_LOCATION` to supported region:
- `us-central1` (recommended)
- `us-east1`
- `europe-west1`
- `asia-southeast1`

## 📞 Getting Help

1. **Check the terminal panel** in the UI - it shows which analysis method is being used
2. **Review application logs** for detailed error messages
3. **Test with the provided script** to isolate issues
4. **Verify GCP project setup** using gcloud commands

## 🎉 Success Indicators

When everything is working correctly, you'll see:
- ✅ Terminal shows "Analysis Method: Vertex AI (Gemini)"
- ✅ Higher confidence scores (0.8-0.95 vs 0.5-0.7)
- ✅ More detailed reasoning in terminal
- ✅ Better agent routing accuracy
- ✅ No error messages in logs

Your AI-powered chatbot is now ready to provide intelligent, context-aware support! 🚀