"""
File management utilities for AgriAdvisor
"""

import os
from pathlib import Path

def ensure_output_directory():
    """Ensure the outputs directory exists"""
    output_dir = Path(__file__).parent.parent.parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    
    # Create .gitkeep file if it doesn't exist
    gitkeep_file = output_dir / ".gitkeep"
    if not gitkeep_file.exists():
        gitkeep_file.touch()
    
    return output_dir

def get_output_path(filename):
    """Get the full path for an output file"""
    output_dir = ensure_output_directory()
    return output_dir / filename

def save_report(filename, content):
    """Save a report to the outputs directory"""
    file_path = get_output_path(filename)
    
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"Error saving {filename}: {e}")
        return False

def list_output_files():
    """List all files in the outputs directory"""
    output_dir = ensure_output_directory()
    return [f for f in output_dir.iterdir() if f.is_file() and f.name != '.gitkeep']