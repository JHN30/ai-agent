import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        # 1. Get the absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # 2. Construct the normalized target path
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        
        # 3. Security Check: Ensure the target is inside the working directory
        # We compare the common path of [working, target] to the working dir itself
        if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        # 4. Check if it's actually a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        # 5. List contents and gather metadata
        items = os.listdir(target_dir)
        output_lines = []
        
        for item in items:
            item_path = os.path.join(target_dir, item)
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            output_lines.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")
        
        return "\n".join(output_lines)

    except Exception as e:
        return f"Error: {str(e)}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)