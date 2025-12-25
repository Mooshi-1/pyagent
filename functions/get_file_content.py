# get_file_content

import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path) -> str:

    try:

        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir: bool = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        

        with open(target_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            if f.read(1):
                file_content_string += f'[... truncated at {MAX_CHARS} "{file_path}"]'

        return file_content_string

    except Exception as e:
        return f'Error: during content checks {file_path}: {e}'