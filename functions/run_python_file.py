import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file at the file path declared starting from the working directory as a reference point.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to the python file that will be run.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="A list of optional command line arguments to pass to the script."
            )
        },
        required=["file_path"]
    ),
)

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_file = os.path.commonpath([abs_path, target_file]) == abs_path

        if valid_target_file == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target_file.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        if args:
            command.extend(args)

        process = subprocess.run(command,cwd=abs_path, capture_output=True, text=True, timeout=30)

        output = ""
        if process.returncode != 0:
            output += f"Process exited with code {process.returncode}\n"
        
        if process.stdout == None and process.stderr == None:
            output += "No output produced.\n"
        
        if process.stdout:
            output += f"STDOUT: {process.stdout}\n"
        if process.stderr:
            output += f"STDERR: {process.stderr}\n"
        return output
    
    except Exception as e:
        return f'Error: executing Python file: {e}'
