import os

def check_file_exists(path):
    """
    Check if file exists
    """
    if not os.path.exists(path):
        print("Error: File not found!")
        return False
    return True