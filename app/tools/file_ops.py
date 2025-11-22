import os
from pathlib import Path
from typing import Dict, Any, Optional, List

# Global configuration for the workspace
WORKSPACE_DIR = Path("./agent_workspace")

def _get_root_path() -> Path:
    """Helper to ensure workspace exists and return the Path object."""
    if not WORKSPACE_DIR.exists():
        WORKSPACE_DIR.mkdir(parents=True, exist_ok=True)
    return WORKSPACE_DIR

def write_file(file_path: str, content: str) -> Dict[str, Any]:
    """
    Writes content to a file within the workspace. 
    Automatically creates parent directories if they don't exist.

    Args:
        file_path (str): The path to the file (relative to workspace).
        content (str): The text content to write.

    Returns:
        dict: A dictionary containing 'status' and 'message' (or 'error_message').
    """
    try:
        root = _get_root_path()
        target_path = root / file_path
        
        # Security check
        if not root in target_path.resolve().parents and root != target_path.resolve():
            pass # In a real app, you might want to raise an error here for path traversal
            
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(content)
            
        return {
            "status": "success",
            "message": f"Successfully wrote {len(content)} characters to '{file_path}'.",
            "file_path": str(file_path)
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Failed to write file '{file_path}': {str(e)}"
        }

def read_file(file_path: str) -> Dict[str, Any]:
    """
    Reads the text content of a specific file from the workspace.

    Args:
        file_path (str): The path to the file to read.

    Returns:
        dict: A dictionary containing 'status' and 'content' (or 'error_message').
    """
    try:
        root = _get_root_path()
        target_path = root / file_path
        
        if not target_path.exists():
            return {
                "status": "error",
                "error_message": f"File '{file_path}' does not exist."
            }
        
        if not target_path.is_file():
            return {
                "status": "error",
                "error_message": f"Path '{file_path}' is a directory, not a file."
            }

        with open(target_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        return {
            "status": "success",
            "content": content,
            "file_path": str(file_path)
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Failed to read file '{file_path}': {str(e)}"
        }

def list_directory(dir_path: str = ".") -> Dict[str, Any]:
    """
    Lists files and subdirectories within the workspace.

    Args:
        dir_path (str, optional): The directory to list relative to workspace. Defaults to ".".

    Returns:
        dict: A dictionary containing 'status' and a list of 'items'.
    """
    try:
        root = _get_root_path()
        target_path = root / dir_path
        
        if not target_path.exists():
            return {
                "status": "error",
                "error_message": f"Directory '{dir_path}' does not exist."
            }
            
        if not target_path.is_dir():
            return {
                "status": "error",
                "error_message": f"Path '{dir_path}' is not a directory."
            }
        
        items = os.listdir(target_path)
        structured_items = []
        
        for item in items:
            full_item_path = target_path / item
            item_type = "directory" if full_item_path.is_dir() else "file"
            structured_items.append({"name": item, "type": item_type})
        
        return {
            "status": "success",
            "directory": str(dir_path),
            "items": structured_items,
            "count": len(items)
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Failed to list directory '{dir_path}': {str(e)}"
        }

if __name__ == "__main__":
    # Simple test
    print(write_file("test_func.txt", "Hello from function!"))
    print(read_file("test_func.txt"))