import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the content of a file relative to the working directory to a maximum of 10000 characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to pull text from to present to a user.",
            ),
        },
        required = ["file_path"]
    ),
)

def get_file_content(working_directory: str, file_path: str) -> str:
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
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{target_file}"'
        
        with open(target_file, "r") as f:
            read_doc = f.read(10000)
            if f.read(10000):
                read_doc += f'[...File "{file_path}" truncated at 10000 characters]'
            return read_doc

    except Exception as e:
        return f'Error: {e}'