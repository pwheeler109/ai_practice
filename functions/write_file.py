import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites the content of a file with the content provided.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to the file content will be written to.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the file."
            )
        },
        required=["file_path", "content"]
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        #print(f"Working Directory: {working_directory}")
        #print(f"File Path: {file_path}")

        abs_path = os.path.abspath(working_directory)
        #print(f"Absolute Path: {abs_path}")

        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        #print(f"Target File: {target_file}")

        valid_target_dir = os.path.commonpath([abs_path, target_file]) == abs_path
        #print(f"Valid Target?: {valid_target_dir}")

        if valid_target_dir == False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_file), exist_ok=True)

        with open(target_file, "w") as f:
            #print("Attempting to write content")
            f.write(content)
        
        with open(target_file, "r") as f:
            #print("Attempting to read content")
            if f.read(1):
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
            else:
                return "No file created."
    
    except Exception as e:
        return f"Error: {e}"