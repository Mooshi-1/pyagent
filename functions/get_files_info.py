from pathlib import Path
import os
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory=".") -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    
    
    dircontents = ""
    try:
        for file in os.listdir(target_dir):
            name = file
            item = os.path.join(target_dir, file)
            size = os.path.getsize(item)
        # filecheck = os.path.isfile()
            dircheck = os.path.isdir(item)
            dircontents += f"- {name}: file_size={size} bytes, is_dir={dircheck}\n"
    except Exception as e:
        return f'Error: {e} while iterating directory "{target_dir}"'
    
    return dircontents