import os
import subprocess

def run_python_file(working_directory, file_path, args=None):

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir: bool = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a python file'
        
    #    print(f"running {target_path}")
        command = ["python", target_path]

        if args:
            command.extend(args)

        output_string = ""
        complete = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30.0)

    #    print(complete.returncode)
        if complete.returncode != 0:
            output_string += f"Process exited with code {complete.returncode}\n"
        if complete.stdout == "" and complete.stderr == "":
            output_string += f"No output produced\n"
        else:
            output_string += f"STDOUT: {complete.stdout}\n"
            output_string += f"STDERR: {complete.stderr}\n"

        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"