#!/usr/bin/env python3
"""
Quick installation script for the Dirt Detection web application.
"""
import subprocess

def run_command(cmd, cwd=None):
    """Run a shell command and print the result."""
    try:
        subprocess.run(cmd, shell=True, cwd=cwd, check=True,
                       capture_output=True, text=True)
        print(f"OK: {cmd}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"FAILED: {cmd}")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("Installing dependencies...")

    print("\nInstalling backend dependencies...")
    if not run_command("pip install -r requirements.txt", cwd="backend"):
        print("Backend dependency installation failed.")
        return False

    print("\nInstallation complete!")
    print("\nNext steps:")
    print("1. Download best.pt from the link in the README and place it in backend/models/")
    print("2. Start the backend:  cd backend && python main.py")
    print("3. Open the frontend:  open frontend/index.html in your browser")

    return True

if __name__ == "__main__":
    main()
