import os
from google.genai import types



def write_file(working_directory, file_path, content):
    try:

        absolute_path = os.path.abspath(working_directory)
        absolute_file_path = os.path.normpath(os.path.join(absolute_path, file_path))

       
        if os.path.commonpath([absolute_path, absolute_file_path]) != absolute_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(absolute_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'


        with open(absolute_file_path, 'w') as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error writing file "{file_path}": {e}'





schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text content to a specified file within the working directory (overwriting if the file exists)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description='Text content to write to the file',
            )
        },
        required=["file_path", "content"],
    ),
)