import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:
        # 1. Path Validation (Sandbox Security)
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))
        
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # 2. Check if file exists and is a regular file
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # 3. Read content with truncation check
        with open(abs_file_path, 'r', encoding='utf-8') as f:
            content = f.read(MAX_CHARS)
            
            # Check if there's more content left
            if f.read(1):
                content += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            
            return content

    except Exception as e:
        return f"Error: {str(e)}"