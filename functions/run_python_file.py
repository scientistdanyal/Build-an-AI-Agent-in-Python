import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):


    try:
        absolute_path = os.path.abspath(working_directory)
        absolute_file_path = os.path.normpath(os.path.join(absolute_path, file_path))

        if os.path.commonpath([absolute_path, absolute_file_path]) != absolute_path:
            return f'Error: Cannot run "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(absolute_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not absolute_file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        
        command = ['python', absolute_file_path]


        if args:
            command.extend(args)
        
        result = subprocess.run(command, capture_output=True, text=True)
        # capture output stdout and stderr
        stdout, stderr = result.stdout, result.stderr
        return f'stdout: {stdout}\nstderr: {stderr}'
    except Exception as e:
        return f"Error: executing Python file: {e}"





schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file within the working directory and returns its output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of command-line arguments to pass to the Python file",
                items=types.Schema(
                    type=types.Type.STRING,
                ),
            ),
        },
        required=["file_path"],
    )
)