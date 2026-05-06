import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads file content from a specified file relative to the working directory, truncating at MAX_CHARS",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to list file content from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

    if valid_target_dir is False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    valid_file = os.path.isfile(target_path)
    if valid_file is False:
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_path, "r") as f:
            try:
                file_content_string = f.read(MAX_CHARS)
                # After reading the first MAX_CHARS...
                if f.read(1):
                    file_content_string += f'[...File "{target_path}" truncated at {MAX_CHARS} characters]'
                return file_content_string
            except Exception as e:
                return f'Error: {e}'                 
    except Exception as e:
        return f'Error: {e}'