# 🌐 GCP Setup Through Web Console (No CLI Required)

This guide shows you how to set up Google Cloud Platform for the chatbot using only the web interface, without installing gcloud CLI.

## 🎯 Overview

You'll need to:
1. Create/configure a GCP project
2. Enable required APIs
3. Create a service account
4. Download the service account key
5. Configure your local environment

## 📋 Step-by-Step Web Console Setup

### Step 1: Create or Select Project

1. **Go to Google Cloud Console**: https://console.cloud.google.com
2. **Sign in** with your Google account
3. **Create New Project** (or select existing):
   - Click the project dropdown at the top
   - Click "New Project"
   - Enter project name: `chatbot-project` (or your preferred name)
   - Note the **Project ID** (you'll need this later)
   - Click "Create"

### Step 2: Enable Required APIs

1. **Navigate to APIs & Services**:
   - In the left sidebar, click "APIs & Services" → "Library"
   
2. **Enable Vertex AI API**:
   - Search for "Vertex AI API"
   - Click on it
   - Click "Enable"
   - Wait for it to be enabled

3. **Enable AI Platform API**:
   - Search for "AI Platform API" 
   - Click on it
   - Click "Enable"
   - Wait for it to be enabled

### Step 3: Create Service Account

1. **Navigate to Service Accounts**:
   - In the left sidebar, click "IAM & Admin" → "Service Accounts"

2. **Create Service Account**:
   - Click "Create Service Account"
   - **Service account name**: `chatbot-service`
   - **Service account ID**: `chatbot-service` (auto-filled)
   - **Description**: `Service account for chatbot AI features`
   - Click "Create and Continue"

3. **Grant Permissions**:
   - In "Grant this service account access to project"
   - Click "Select a role" dropdown
   - Search for and select: **"Vertex AI User"**
   - Click "Continue"
   - Click "Done"

### Step 4: Create and Download Key

1. **Find Your Service Account**:
   - You should see `chatbot-service@your-project-id.iam.gserviceaccount.com` in the list

2. **Create Key**:
   - Click on the service account email
   - Go to the "Keys" tab
   - Click "Add Key" → "Create new key"
   - Select "JSON" format
   - Click "Create"

3. **Handle the Key (Two Possible Scenarios)**:

   **Scenario A: Automatic Download**
   - The key file downloads automatically as `your-project-id-xxxxx.json`
   - Rename it to `chatbot-key.json`
   - Move it to your project folder

   **Scenario B: Text Display (Your Situation)**
   - The key appears as text in the browser
   - **Copy the entire JSON text** (it looks like this):
   ```json
   {
     "type": "service_account",
     "project_id": "your-project-id",
     "private_key_id": "xxxxx",
     "private_key": "-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----\n",
     "client_email": "chatbot-service@your-project-id.iam.gserviceaccount.com",
     "client_id": "xxxxx",
     "auth_uri": "https://accounts.google.com/o/oauth2/auth",
     "token_uri": "https://oauth2.googleapis.com/token",
     "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
     "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/chatbot-service%40your-project-id.iam.gserviceaccount.com"
   }
   ```

4. **Create the Key File Manually**:
   
   **Step-by-step for Windows:**
   - Right-click in your project folder
   - Select "New" → "Text Document"
   - Rename it to `chatbot-key.json` (remove `.txt` extension)
   - Open it with Notepad or your preferred editor
   - Paste the JSON content from GCP console
   - Save the file (Ctrl+S)

   **Step-by-step for Mac/Linux:**
   - Open Terminal in your project folder
   - Run: `touch chatbot-key.json`
   - Open with text editor: `nano chatbot-key.json` or use VS Code
   - Paste the JSON content
   - Save the file

   **Using any text editor:**
   - Create new file
   - Paste the JSON content
   - Save as `chatbot-key.json`
   - **Important**: Choose "All Files" in save dialog and type `.json` extension

5. **Verify the File**:
   - The file should be in your project root
   - It should contain valid JSON (starts with `{` and ends with `}`)
   - File size should be around 2-3 KB

## 🔧 Local Configuration

### Step 1: Verify Your Key File

Before configuring, make sure your `chatbot-key.json` file:
- ✅ Is in your project root directory
- ✅ Contains valid JSON (starts with `{`, ends with `}`)
- ✅ Has the correct service account email
- ✅ Is saved as `.json` extension (not `.txt`)

**Example file structure:**
```
your-project/
├── chatbot-key.json    ← Your service account key
├── .env.example        ← Template file
├── app.py             ← Main application
└── agents/            ← Agent code
```

### Step 2: Create .env File

1. **Copy the template**:
   ```bash
   cp .env.example .env
   ```

2. **Edit .env file** with your details:
   ```bash
   # Replace with your actual project ID from Step 1
   GOOGLE_CLOUD_PROJECT=your-project-id-here
   
   # Path to your key file (should be in project root)
   GOOGLE_APPLICATION_CREDENTIALS=./chatbot-key.json
   
   # Vertex AI region (default is fine)
   VERTEX_AI_LOCATION=us-central1
   ```

### Step 3: Double-Check File Paths

Make sure your file structure looks like this:
```
your-project/
├── .env                     ← Contains your project ID
├── chatbot-key.json        ← Contains your service account key
├── app.py
├── run_local.py
└── agents/
```

### Step 4: Install Required Libraries

```bash
# Install GCP libraries for AI features
pip install google-cloud-aiplatform vertexai
```

### Step 5: Test the Setup

```bash
# Test if everything works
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
✅ Vertex AI initialized successfully
Method: vertex_ai
Agent: transport
Confidence: 0.95
Reasoning: User is asking about cab booking which is handled by transport services
```

## 🚀 Run Your Chatbot

```bash
# Run with AI-powered context analysis
python run_local.py

# Open browser to: http://localhost:8080
```

**Check the terminal panel** - you should see:
- `Analysis Method: Vertex AI (Gemini)`
- Higher confidence scores (0.8-0.95)
- Detailed reasoning for agent selection

## 📁 File Structure After Setup

```
your-project/
├── .env                    # Your configuration
├── chatbot-key.json       # Downloaded service account key
├── app.py                 # Main application
├── run_local.py          # Local development server
└── agents/               # Agent code
```

## 🔒 Security Notes

### ✅ Do's:
- Keep `chatbot-key.json` secure and private
- Add `chatbot-key.json` to `.gitignore`
- Don't share the key file with others
- Rotate keys periodically

### ❌ Don'ts:
- Never commit the key file to version control
- Don't share your project ID publicly
- Don't use the same key for multiple projects

## 💰 Cost Information

### Vertex AI Pricing (Gemini 1.5 Flash):
- **Very low cost**: ~$0.000015 per query
- **Free tier**: Generous limits for testing
- **Monthly estimate**: 
  - 100 queries/day = ~$0.45/month
  - 1000 queries/day = ~$4.50/month

### Monitor Usage:
1. Go to **Billing** in GCP Console
2. Set up **Budget Alerts**
3. Monitor **Vertex AI** usage

## 🔧 Troubleshooting

### Issue: "Permission denied"
**Solution**: 
1. Check service account has "Vertex AI User" role
2. Verify the key file path in `.env`
3. Ensure APIs are enabled

### Issue: "Project not found"
**Solution**:
1. Double-check project ID in `.env`
2. Ensure you're using the Project ID, not Project Name
3. Verify project exists in console

### Issue: "Key file not found"
**Solution**:
1. Check file path: `./chatbot-key.json`
2. Ensure file is in project root directory
3. Verify file permissions
4. Make sure file extension is `.json` not `.txt`

### Issue: "Invalid key file format"
**Solution**:
1. Open `chatbot-key.json` in text editor
2. Verify it starts with `{` and ends with `}`
3. Check for any extra characters or formatting
4. Re-copy the JSON from GCP console if needed

### Issue: Key shows as text instead of downloading
**This is normal!** Follow these steps:
1. **Select all the JSON text** in the browser (Ctrl+A)
2. **Copy it** (Ctrl+C)
3. **Open text editor** (Notepad, VS Code, etc.)
4. **Paste the content** (Ctrl+V)
5. **Save as** `chatbot-key.json` in your project folder
6. **Important**: Choose "All Files" and type `.json` extension manually

### Issue: "API not enabled"
**Solution**:
1. Go to APIs & Services → Library
2. Search for "Vertex AI API"
3. Click "Enable" if not already enabled

## 🎉 Success Checklist

- [ ] GCP project created
- [ ] Vertex AI API enabled
- [ ] Service account created with "Vertex AI User" role
- [ ] Key file downloaded and renamed to `chatbot-key.json`
- [ ] `.env` file configured with correct project ID
- [ ] GCP libraries installed (`pip install google-cloud-aiplatform vertexai`)
- [ ] Test script shows "Method: vertex_ai"
- [ ] Chatbot runs with AI-powered analysis

## 📞 Getting Help

If you encounter issues:

1. **Check the terminal panel** in the chatbot UI
2. **Verify project ID** matches exactly (case-sensitive)
3. **Confirm key file location** and permissions
4. **Review GCP Console** for any error messages
5. **Test with simple query** like "How to book cab?"

## 🔄 Alternative: App Engine Deployment (No Local Setup)

If local setup is challenging, you can deploy directly to App Engine:

1. **Update `app.yaml`**:
   ```yaml
   env_variables:
     GOOGLE_CLOUD_PROJECT: "your-project-id-here"
   ```

2. **Deploy via Cloud Shell** (in GCP Console):
   - Click "Activate Cloud Shell" (terminal icon)
   - Upload your project files
   - Run: `gcloud app deploy`

This way, you don't need local GCP setup at all!

---

**🎯 You're all set!** Your chatbot now has AI-powered context analysis without needing to install any CLI tools.