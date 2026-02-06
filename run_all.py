import subprocess
import time
import sys
import os

def run_backend():
    print("Starting FastAPI backend...")
    return subprocess.Popen([sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"])

def run_frontend():
    print("Starting Streamlit frontend...")
    # Streamlit needs to be run via 'streamlit run'
    return subprocess.Popen(["streamlit", "run", "frontend/app.py"])

if __name__ == "__main__":
    backend_proc = None
    frontend_proc = None
    try:
        backend_proc = run_backend()
        time.sleep(3) # Give backend a moment to start
        frontend_proc = run_frontend()
        
        print("\nBoth services are running!")
        print("Backend: http://localhost:8000")
        print("Frontend: http://localhost:8501")
        print("\nPress Ctrl+C to stop both.")
        
        while True:
            time.sleep(1)
            if backend_proc.poll() is not None:
                print("Backend process terminated.")
                break
            if frontend_proc.poll() is not None:
                print("Frontend process terminated.")
                break
                
    except KeyboardInterrupt:
        print("\nStopping services...")
    finally:
        if backend_proc:
            backend_proc.terminate()
        if frontend_proc:
            frontend_proc.terminate()
        print("Done.")
