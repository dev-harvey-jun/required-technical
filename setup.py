"""
Quick setup script for Thoughtful AI Customer Support Agent
"""

import subprocess
import sys
import os


def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True


def install_requirements():
    """Install required packages."""
    print("\n📦 Installing required packages...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ All packages installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install packages")
        return False


def verify_data_file():
    """Verify data file exists."""
    if os.path.exists("data.json"):
        print("✅ Data file found")
        return True
    else:
        print("❌ data.json not found")
        return False


def main():
    """Run setup process."""
    print("=" * 60)
    print("Thoughtful AI Agent - Setup".center(60))
    print("=" * 60 + "\n")
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Verify data file
    if not verify_data_file():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("✅ Setup Complete!".center(60))
    print("=" * 60)
    print("\nYou can now run the application:")
    print("  • Web UI:  streamlit run app.py")
    print("  • CLI:     python cli.py")
    print("  • Tests:   python test_agent.py")
    print()


if __name__ == "__main__":
    main()

