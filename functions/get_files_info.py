import os
from google.genai import types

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

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        else:
            #return f'Success: "{directory}" is within the working directory'
        
            files = []
            for file in os.listdir(target_dir):
                file_size = os.path.getsize(os.path.join(target_dir, file))
                is_dir = os.path.isdir(os.path.join(target_dir, file))
                string_to_add = f"- {file}: file_size={file_size}, is_dir={is_dir}"
                files.append(string_to_add)
            result = "\n".join(files)
            return result
            
    except Exception as e:
        return f"Error: {e}"