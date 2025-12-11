# 🔑 Vertex AI API Key Setup Guide

This guide shows you how to set up the chatbot using a Vertex AI API key instead of a service account (easier method).

## 🎯 Overview

If you can't create a service account but have access to a Vertex AI API key, this method is much simpler and requires minimal setup.

## 📋 Step-by-Step Setup

### Step 1: Get Your Vertex AI API Key

If you already have the API key, skip to Step 2. Otherwise:

1. **Go to Google Cloud Console**: https://console.cloud.google.com
2. **Navigate to APIs & Services** → **Credentials**
3. **Click "Create Credentials"** → **API Key**
4. **Copy the generated API key** (it looks like: `AIzaSyC...`)
5. **Optional**: Restrict the key to Vertex AI API for security

### Step 2: Configure Your Environment

1. **Open your `.env` file** in the project folder
2. **Add your API key**:
   ```bash
   # Replace with your actual API key
   VERTEX_AI_API_KEY=AIzaSyC_your_actual_api_key_here
   
   # Keep the existing settings
   VERTEX_AI_LOCATION=us-central1
   ```

3. **Your complete `.env` file should look like**:
   ```bash
   # Flask Configuration
   FLASK_ENV=development
   FLASK_DEBUG=True
   
   # API Key Authentication (EASIEST METHOD)
   VERTEX_AI_API_KEY=AIzaSyC_your_actual_api_key_here
   
   # Optional: Project ID (recommended but not required)
   GOOGLE_CLOUD_PROJECT=your-project-id
   
   # Vertex AI Configuration
   VERTEX_AI_LOCATION=us-central1
   ```

### Step 3: Install Required Libraries

```bash
# Install GCP libraries for AI features
pip install google-cloud-aiplatform vertexai
```

### Step 4: Test Your Setup

```bash
# Test if the API key works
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

**Expected Success Output:**
```
✅ Vertex AI initialized with API key
Method: vertex_ai
Agent: transport
Confidence: 0.95
Reasoning: User is asking about cab booking which is handled by transport services
```

### Step 5: Run Your Chatbot

```bash
# Run with AI-powered context analysis
python run_local.py

# Open browser to: http://localhost:8080
```

**Check the terminal panel** - you should see:
- `Analysis Method: Vertex AI (Gemini)`
- Higher confidence scores (0.8-0.95)
- Detailed reasoning for agent selection

## 🔒 Security Notes

### ✅ API Key Best Practices:
- Keep your API key private and secure
- Don't commit it to version control
- Add `.env` to your `.gitignore` file
- Consider restricting the key to specific APIs
- Rotate keys periodically

### 🔧 API Key Restrictions (Recommended):
1. In GCP Console → APIs & Services → Credentials
2. Click on your API key
3. Under "API restrictions" → Select "Restrict key"
4. Choose "Vertex AI API"
5. Save

## 💰 Cost Information

Same as service account method:
- **Very low cost**: ~$0.000015 per query
- **Free tier**: Generous limits for testing
- **Monthly estimate**: 
  - 100 queries/day = ~$0.45/month
  - 1000 queries/day = ~$4.50/month

## 🔧 Troubleshooting

### Issue: "API key not found"
**Solution**:
1. Check `.env` file has `VERTEX_AI_API_KEY=your-key`
2. Verify no extra spaces around the key
3. Ensure the key starts with `AIzaSy`

### Issue: "Permission denied"
**Solution**:
1. Verify the API key is valid
2. Check if Vertex AI API is enabled in your project
3. Ensure the key isn't restricted to other APIs

### Issue: "Invalid API key"
**Solution**:
1. Generate a new API key in GCP Console
2. Make sure you copied the complete key
3. Check for any extra characters or spaces

## 🆚 API Key vs Service Account

### API Key Method (Your Situation):
- ✅ **Easier setup** - just one key to configure
- ✅ **No file management** - just environment variable
- ✅ **Works immediately** - no complex authentication
- ⚠️ **Less secure** - key has broader permissions
- ⚠️ **Harder to rotate** - manual process

### Service Account Method:
- ✅ **More secure** - fine-grained permissions
- ✅ **Better for production** - enterprise-grade security
- ✅ **Easier rotation** - automated key management
- ❌ **Complex setup** - requires service account creation
- ❌ **File management** - need to handle JSON key files

## 🎉 Success Checklist

- [ ] Vertex AI API key obtained from GCP Console
- [ ] `.env` file updated with `VERTEX_AI_API_KEY`
- [ ] GCP libraries installed (`pip install google-cloud-aiplatform vertexai`)
- [ ] Test script shows "Method: vertex_ai"
- [ ] Chatbot runs with AI-powered analysis
- [ ] Terminal panel shows "Vertex AI (Gemini)"

## 🚀 You're All Set!

Your chatbot now uses AI-powered context analysis with just an API key - much simpler than service accounts! The system will automatically detect and use the API key for authentication.

---

**🎯 Next Steps:**
1. Add your API key to `.env`
2. Run `python run_local.py`
3. Test with queries like "How to book cab?"
4. Watch the terminal panel for AI analysis details