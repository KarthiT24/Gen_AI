#!/usr/bin/env python3
"""
Deployment helper script for GCP
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"   Error: {e.stderr}")
        return None

def check_prerequisites():
    """Check if required tools are installed"""
    print("🔍 Checking prerequisites...")
    
    # Check if gcloud is installed
    result = run_command("gcloud --version", "Checking gcloud CLI")
    if result is None:
        print("❌ Google Cloud SDK not found. Please install it first:")
        print("   https://cloud.google.com/sdk/docs/install")
        return False
    
    # Check if project is set
    result = run_command("gcloud config get-value project", "Checking GCP project")
    if result is None or result.strip() == "":
        print("❌ No GCP project set. Please run:")
        print("   gcloud config set project YOUR_PROJECT_ID")
        return False
    
    print(f"✅ Using GCP project: {result.strip()}")
    return True

def deploy_to_app_engine():
    """Deploy to Google App Engine"""
    print("\n🚀 Deploying to Google App Engine...")
    
    # Check if app.yaml exists
    if not os.path.exists('app.yaml'):
        print("❌ app.yaml not found. Please ensure it exists in the project root.")
        return False
    
    # Deploy
    result = run_command("gcloud app deploy --quiet", "Deploying to App Engine")
    if result is None:
        return False
    
    # Get the URL
    result = run_command("gcloud app browse --no-launch-browser", "Getting application URL")
    if result:
        print(f"🎉 Deployment successful!")
        print(f"🌐 Your chatbot is available at: {result.strip()}")
    
    return True

def deploy_to_cloud_run():
    """Deploy to Google Cloud Run"""
    print("\n🚀 Deploying to Google Cloud Run...")
    
    project_id = run_command("gcloud config get-value project", "Getting project ID")
    if not project_id:
        return False
    
    project_id = project_id.strip()
    
    # Build the container
    build_cmd = f"gcloud builds submit --tag gcr.io/{project_id}/chatbot-app"
    result = run_command(build_cmd, "Building container image")
    if result is None:
        return False
    
    # Deploy to Cloud Run
    deploy_cmd = f"""gcloud run deploy chatbot-service \
        --image gcr.io/{project_id}/chatbot-app \
        --platform managed \
        --region us-central1 \
        --allow-unauthenticated \
        --port 8080 \
        --memory 512Mi \
        --cpu 1"""
    
    result = run_command(deploy_cmd, "Deploying to Cloud Run")
    if result is None:
        return False
    
    # Get service URL
    url_cmd = """gcloud run services describe chatbot-service \
        --platform managed \
        --region us-central1 \
        --format 'value(status.url)'"""
    
    result = run_command(url_cmd, "Getting service URL")
    if result:
        print(f"🎉 Deployment successful!")
        print(f"🌐 Your chatbot is available at: {result.strip()}")
    
    return True

def main():
    print("🚀 Multi-Agent Chatbot Deployment Script")
    print("=" * 50)
    
    if not check_prerequisites():
        sys.exit(1)
    
    print("\nChoose deployment option:")
    print("1. Google App Engine (Recommended)")
    print("2. Google Cloud Run")
    print("3. Exit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        success = deploy_to_app_engine()
    elif choice == "2":
        success = deploy_to_cloud_run()
    elif choice == "3":
        print("👋 Deployment cancelled")
        sys.exit(0)
    else:
        print("❌ Invalid choice")
        sys.exit(1)
    
    if success:
        print("\n✅ Deployment completed successfully!")
        print("\n📋 Next steps:")
        print("   1. Test the deployed application")
        print("   2. Monitor logs: gcloud app logs tail -s default")
        print("   3. Update DNS if needed")
    else:
        print("\n❌ Deployment failed. Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()