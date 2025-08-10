"""
Build script to create executable for HEIC to PNG converter
"""
import subprocess
import sys
from pathlib import Path

def build_exe():
    """Build the executable using PyInstaller"""
    
    # PyInstaller command
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",                    # Create single executable file
        "--windowed",                   # Hide console window (GUI app)
        "--name=HEIC_to_PNG_Converter_v2", # Name of the executable
        "--icon=NONE",                  # No icon (you can add one later)
        "--add-data=*.py;.",           # Include Python files
        "--hidden-import=PIL._tkinter_finder",  # Ensure tkinter works
        "--hidden-import=pillow_heif",  # Ensure pillow_heif is included
        "--hidden-import=concurrent.futures",  # Ensure ThreadPoolExecutor works
        "main.py"                       # Main script
    ]
    
    print("Building executable...")
    print("Command:", " ".join(cmd))
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✓ Build successful!")
        print(f"Executable created: dist/HEIC_to_PNG_Converter_v2.exe")
        return True
    except subprocess.CalledProcessError as e:
        print("✗ Build failed!")
        print("Error output:", e.stderr)
        return False

if __name__ == "__main__":
    success = build_exe()
    if success:
        exe_path = Path("dist/HEIC_to_PNG_Converter_v2.exe")
        if exe_path.exists():
            print(f"\n🎉 Executable ready!")
            print(f"📁 Location: {exe_path.absolute()}")
            print(f"📦 Size: {exe_path.stat().st_size / (1024*1024):.1f} MB")
            print("\nYou can now share this .exe file with your dad!")
            print("✨ Now with parallel processing for faster conversions!")
        else:
            print("❌ Executable not found in expected location")
    else:
        print("❌ Failed to create executable")
