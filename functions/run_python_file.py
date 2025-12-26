import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Call subprocess.run on a .py file with args as part of the command",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="args to add to command for subprocess.run",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="single argument to the python file"
                )
            )
        },
        required=["file_path"]
    ),
)


def run_python_file(working_directory, file_path, args=None):

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir: bool = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a file'
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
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