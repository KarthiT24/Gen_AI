#!/usr/bin/env python3
"""
Local development server startup script
"""

import os
import sys
from app import app

def main():
    print("🚀 Starting Multi-Agent Support Chatbot...")
    print("=" * 50)
    
    # Check if all required files exist
    required_files = [
        'agents/context_analyzer.py',
        'agents/orchestrator.py',
        'templates/index.html'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print("❌ Missing required files:")
        for file_path in missing_files:
            print(f"   - {file_path}")
        sys.exit(1)
    
    print("✅ All required files found")
    print("✅ Starting Flask development server...")
    print("\n📱 Access the chatbot at: http://localhost:8080")
    print("🔧 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Run the Flask app
        app.run(
            debug=True,
            host='0.0.0.0',
            port=8080,
            use_reloader=True
        )
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Server error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()