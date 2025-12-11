# Execution Flow & GCP Deployment Guide

This document provides step-by-step instructions for deploying the Multi-Agent Support Chatbot on Google Cloud Platform and understanding the execution flow.

## Prerequisites

### 1. Google Cloud Platform Setup
- Google Cloud account with billing enabled
- A GCP project created
- Google Cloud SDK (gcloud) installed locally

### 2. Required GCP Services
Enable the following APIs in your GCP project:
```bash
gcloud services enable appengine.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable storage.googleapis.com
```

## Deployment Options

### Option 1: Google App Engine (Recommended)

#### Step 1: Prepare Your Environment
```bash
# Clone the repository
git clone <your-repository>
cd multi-agent-chatbot

# Set your GCP project
gcloud config set project YOUR_PROJECT_ID
```

#### Step 2: Configure app.yaml
Update the `app.yaml` file with your specific configuration:
```yaml
runtime: python39

env_variables:
  # Add any required environment variables
  # CUSTOM_CONFIG: "your-value"

automatic_scaling:
  min_instances: 1
  max_instances: 10
  target_cpu_utilization: 0.6
```

#### Step 3: Deploy to App Engine
```bash
# Initialize App Engine (first time only)
gcloud app create --region=us-central

# Deploy the application
gcloud app deploy

# View the deployed application
gcloud app browse
```

#### Step 4: Monitor Deployment
```bash
# View logs
gcloud app logs tail -s default

# Check application status
gcloud app versions list
```

### Option 2: Google Cloud Run

#### Step 1: Build and Deploy Container
```bash
# Set project and region
export PROJECT_ID=your-project-id
export REGION=us-central1

# Build the container image
gcloud builds submit --tag gcr.io/$PROJECT_ID/chatbot-app

# Deploy to Cloud Run
gcloud run deploy chatbot-service \
  --image gcr.io/$PROJECT_ID/chatbot-app \
  --platform managed \
  --region $REGION \
  --allow-unauthenticated \
  --port 8080 \
  --memory 512Mi \
  --cpu 1
```

#### Step 2: Get Service URL
```bash
# Get the service URL
gcloud run services describe chatbot-service \
  --platform managed \
  --region $REGION \
  --format 'value(status.url)'
```

## Local Development Setup

### 1. Environment Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Locally
```bash
# Run the Flask application
python app.py

# Or use the GCP entry point
python main.py
```

### 3. Access Application
Open your browser and navigate to: `http://localhost:8080`

## Configuration Management

### Environment Variables
For production deployment, add environment variables to `app.yaml`:
```yaml
env_variables:
  FLASK_ENV: production
  # Add API keys or other configuration
  # OPENAI_API_KEY: "your-api-key"
  # DATABASE_URL: "your-database-url"
```

### Scaling Configuration
Adjust scaling parameters in `app.yaml`:
```yaml
automatic_scaling:
  min_instances: 1        # Minimum instances
  max_instances: 20       # Maximum instances
  target_cpu_utilization: 0.6  # CPU threshold for scaling
  target_throughput_utilization: 0.7  # Request throughput threshold
```

## Monitoring and Logging

### 1. Application Logs
```bash
# View real-time logs
gcloud app logs tail -s default

# View logs from specific time
gcloud app logs read --since=1h
```

### 2. Performance Monitoring
- Access Google Cloud Console
- Navigate to App Engine > Services
- Monitor metrics: requests, latency, errors, instances

### 3. Health Checks
The application includes a health check endpoint:
- URL: `/health`
- Returns: `{"status": "healthy", "timestamp": "..."}`

## Troubleshooting

### Common Issues

#### 1. Deployment Fails
```bash
# Check build logs
gcloud app logs read --service=default --version=latest

# Verify app.yaml syntax
gcloud app deploy --dry-run
```

#### 2. Application Not Responding
```bash
# Check instance status
gcloud app instances list

# View detailed logs
gcloud app logs read --severity=ERROR
```

#### 3. Memory or CPU Issues
Update resource allocation in `app.yaml`:
```yaml
resources:
  cpu: 1
  memory_gb: 1
  disk_size_gb: 10
```

### Debug Mode
For development, enable debug mode in `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)
```

## Security Considerations

### 1. IAM Permissions
Ensure proper IAM roles:
- App Engine Admin (for deployment)
- Cloud Build Editor (for container builds)
- Storage Admin (for static files)

### 2. Network Security
- App Engine automatically provides HTTPS
- Configure firewall rules if needed:
```bash
gcloud app firewall-rules create 1000 --action allow --source-range "*"
```

### 3. Environment Variables
Never commit sensitive data to version control:
- Use `app.yaml` for environment variables
- Consider Google Secret Manager for sensitive data

## Cost Optimization

### 1. Instance Management
```yaml
# In app.yaml
automatic_scaling:
  min_instances: 0        # Scale to zero when not in use
  max_instances: 5        # Limit maximum instances
```

### 2. Resource Allocation
```yaml
resources:
  cpu: 1
  memory_gb: 0.5         # Use minimum required memory
```

### 3. Monitoring Costs
- Set up billing alerts in GCP Console
- Monitor usage in App Engine dashboard
- Use Cloud Monitoring for detailed metrics

## Backup and Recovery

### 1. Code Backup
- Use Git for version control
- Store repository in Google Cloud Source Repositories or GitHub

### 2. Configuration Backup
- Keep `app.yaml` and configuration files in version control
- Document environment variables and settings

### 3. Disaster Recovery
- Deploy to multiple regions if needed
- Use Cloud Load Balancer for high availability

## Performance Optimization

### 1. Caching
Add caching headers in Flask:
```python
@app.after_request
def after_request(response):
    response.headers['Cache-Control'] = 'public, max-age=300'
    return response
```

### 2. Static Files
Serve static files efficiently:
```yaml
# In app.yaml
handlers:
- url: /static
  static_dir: static
  secure: always
```

### 3. Database Optimization
If adding database later:
- Use Cloud SQL for relational data
- Use Firestore for NoSQL data
- Implement connection pooling

## Next Steps

1. **Deploy the application** using the steps above
2. **Test all agent interactions** to ensure proper routing
3. **Monitor performance** and adjust scaling parameters
4. **Customize agents** based on your organization's specific needs
5. **Add integrations** with existing corporate systems

## Support

For deployment issues:
1. Check GCP Console logs
2. Review the execution flow panel in the application
3. Verify all prerequisites are met
4. Consult Google Cloud documentation for specific error messages