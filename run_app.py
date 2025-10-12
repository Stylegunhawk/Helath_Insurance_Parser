#!/usr/bin/env python3
"""
Main application launcher for Bank Statement Parser
Choose between Streamlit (old) or Flask (new HTML UI)
"""

import sys
import subprocess
import os

def run_flask_app():
    """Run the Flask app with beautiful HTML UI"""
    print("🚀 Starting Bank Parser with Beautiful HTML UI...")
    print("📱 Open your browser to: http://localhost:5000")
    print("✨ Features: Glass morphism, animations, drag & drop upload")
    print("-" * 60)
    
    try:
        subprocess.run([sys.executable, "app_backend.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Shutting down gracefully...")
    except Exception as e:
        print(f"❌ Error starting Flask app: {e}")

def run_streamlit_app():
    """Run the Streamlit app (legacy)"""
    print("🚀 Starting Bank Parser with Streamlit UI...")
    print("📱 Open your browser to: http://localhost:8501")
    print("-" * 60)
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Shutting down gracefully...")
    except Exception as e:
        print(f"❌ Error starting Streamlit app: {e}")

def main():
    print("🏦 Bank Statement Parser")
    print("=" * 50)
    print("Choose your UI:")
    print("1. 🌟 Beautiful HTML UI (Recommended)")
    print("2. 📊 Streamlit UI (Legacy)")
    print("3. ❌ Exit")
    print("-" * 50)
    
    while True:
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == "1":
            run_flask_app()
            break
        elif choice == "2":
            run_streamlit_app()
            break
        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
