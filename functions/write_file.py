import os

def write_file(working_directory, file_path, content):

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir: bool = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}", its a directory'
        
        os.makedirs(os.path.dirname(target_path), exist_ok=True)

        with open(target_path, "w") as f:
            length = f.write(content)
        
        return f'Succesffuly wrote content to "{file_path} ({length} characters written)'     

    except Exception as e:
        return f"Error: write file {file_path}:{content} | {e}"    