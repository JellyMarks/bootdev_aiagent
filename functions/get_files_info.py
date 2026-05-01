import os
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

def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if valid_target_dir is False:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    valid_dir = os.path.isdir(target_dir)
    if valid_dir is False:
        return f'Error: "{directory}" is not a directory'
    
    try:
        contents = os.listdir(target_dir)
    except:
        return f'Error: {target_dir} has no contents'
    dir_contents = []
    for content in contents:
        item_path = os.path.join(target_dir, content)
        item_name = content
        try:
            item_file_size = os.path.getsize(item_path)
        except:
            return f'Error: Cannot get size of {item_name}'
        item_valid_dir = os.path.isdir(item_path)
        file_info = (f'- {item_name}: file_size={item_file_size}, is_dir={item_valid_dir}')
        dir_contents.append(file_info)
    return "\n".join(dir_contents)