"""
Patch script to fix PIL.Image.ANTIALIAS compatibility issue in easyocr
Run this after installing requirements: python fix_easyocr_pillow.py
"""
import os
import sys
from pathlib import Path

def find_easyocr_path():
    """Find the easyocr installation directory"""
    try:
        import easyocr
        easyocr_path = Path(easyocr.__file__).parent
        return easyocr_path
    except ImportError:
        print("❌ easyocr is not installed. Please install it first.")
        sys.exit(1)

def patch_file(file_path):
    """Replace Image.ANTIALIAS with Image.LANCZOS in a file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if 'Image.ANTIALIAS' in content:
            content = content.replace('Image.ANTIALIAS', 'Image.LANCZOS')
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        return False
    except Exception as e:
        print(f"⚠️  Error patching {file_path}: {e}")
        return False

def main():
    print("🔍 Finding easyocr installation...")
    easyocr_path = find_easyocr_path()
    print(f"✅ Found easyocr at: {easyocr_path}")
    
    # Files that commonly use Image.ANTIALIAS in easyocr
    files_to_check = [
        'utils.py',
        'recognition.py',
        'detection.py',
        'imgproc.py',
    ]
    
    patched_count = 0
    print("\n🔧 Patching files...")
    
    for filename in files_to_check:
        file_path = easyocr_path / filename
        if file_path.exists():
            if patch_file(file_path):
                print(f"✅ Patched: {filename}")
                patched_count += 1
            else:
                print(f"ℹ️  No changes needed: {filename}")
        else:
            print(f"⚠️  File not found: {filename}")
    
    # Also check subdirectories
    for py_file in easyocr_path.rglob('*.py'):
        if py_file.name not in files_to_check:
            if patch_file(py_file):
                print(f"✅ Patched: {py_file.relative_to(easyocr_path)}")
                patched_count += 1
    
    print(f"\n✨ Done! Patched {patched_count} file(s).")
    print("You can now run your application.")

if __name__ == "__main__":
    main()
