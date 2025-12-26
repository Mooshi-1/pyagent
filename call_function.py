from google.genai import types
import functions.get_files_info

available_functions = types.Tool(
    function_declarations=[functions.get_files_info.schema_get_files_info],
)
