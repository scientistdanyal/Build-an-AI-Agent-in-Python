import os
from webbrowser import get




def get_files_info(working_directory, directory="."):

    try:
        absolute_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_path, directory))

        if os.path.commonpath([absolute_path, target_dir]) != absolute_path:
            return f'Error: Cannot list "{directory}" as it is outside the working directory'
        
        files_info = []
        
        if not os.path.isdir(target_dir):
            return f'Error: {target_dir} is not a directory'


        for filename in os.listdir(target_dir):
            file_path = os.path.join(target_dir, filename)
            is_dir = os.path.isdir(file_path)
            file_size = os.path.getsize(file_path)
            files_info.append(
                f"- {filename}: file_size: {file_size} bytes, is_directory: {is_dir}"
            )
        return "\n".join(files_info)
    except Exception as e:
        return f'Error listing files: {e}'




