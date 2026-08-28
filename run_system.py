"""
ChemSafe-Sense Master System Launcher
Starts the FastAPI Backend, WebSockets Telemetry Hub, Virtual Lab Simulator,
and launches the interactive Web Control Center in your default browser.
"""

import os
import sys
import time
import webbrowser
import subprocess

def main():
    print("=" * 70)
    print("   ChemSafe-Sense: Laboratory Liquid Leak Detection System")
    print("   Laboratory-Scale Prototype & Emergency Response Center")
    print("=" * 70)
    
    # Ensure current directory is in sys.path
    project_root = os.path.dirname(os.path.abspath(__file__))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
        
    print("\n[1/3] Verifying Python Dependencies...")
    try:
        import fastapi
        import uvicorn
        import sqlalchemy
        import aiosqlite
        import httpx
        import paho.mqtt
        print("  ✓ All required dependencies are present.")
    except ImportError as e:
        print(f"  ! Missing dependency: {e.name}. Installing requirements...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", os.path.join(project_root, "backend", "requirements.txt")])
        print("  ✓ Dependencies installed successfully.")

    host = "127.0.0.1"
    port = 8000
    dashboard_url = f"http://{host}:{port}/"
    
    print("\n[2/3] Starting ChemSafe-Sense Backend Services...")
    print(f"  • REST API & WebSockets Hub: http://{host}:{port}/api/health")
    print(f"  • Interactive Control Center: {dashboard_url}")
    print(f"  • Virtual Lab Node Simulator: Active (2.0s telemetry interval)")
    print(f"  • Multi-Channel Alert Engine: Active")

    print("\n[3/3] Launching Web Browser Dashboard...")
    try:
        webbrowser.open(dashboard_url)
    except Exception:
        pass
        
    print("\n" + "=" * 70)
    print("  SYSTEM ONLINE & MONITORING. Press Ctrl+C to terminate.")
    print("=" * 70 + "\n")
    
    import uvicorn
    uvicorn.run("backend.app:app", host=host, port=port, log_level="info", reload=False)

if __name__ == "__main__":
    main()
