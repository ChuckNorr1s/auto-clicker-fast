import os
import subprocess
import sys
import shutil

def install_requirements():
    print("Checking/Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller", "pynput"])
    except subprocess.CalledProcessError:
        print("Failed to install requirements.")
        sys.exit(1)

def build_app():
    print("Building Executable...")
    
    # PyInstaller arguments
    # --noconsole: Don't show terminal window
    # --onefile: Bundle everything into a single exe
    # --name: Output name
    args = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconsole",
        "--onefile",
        "--name=AutoClickerFast",
        "main.py"
    ]
    
    try:
        subprocess.check_call(args)
        print("\nBuild Successful!")
        print(f"Executable is located at: {os.path.abspath('dist/AutoClickerFast.exe')}")
    except subprocess.CalledProcessError:
        print("\nBuild Failed.")
        sys.exit(1)

def clean():
    print("Cleaning up build artifacts...")
    if os.path.exists("build"):
        shutil.rmtree("build")
    if os.path.exists("AutoClickerFast.spec"):
        os.remove("AutoClickerFast.spec")

if __name__ == "__main__":
    # Ensure we are in the script's directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    install_requirements()
    build_app()
    clean()
    
    input("\nPress Enter to exit...")
