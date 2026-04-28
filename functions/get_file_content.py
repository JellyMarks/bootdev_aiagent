import os
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

    if valid_target_dir is False:
        return (f'Error: Cannot list "{file_path}" as it is outside the permitted working directory')
    
    valid_file = os.path.isfile(file_path)
    if valid_file is False:
        return (f'Error: "{file_path}" is not a file')

    with open(file_path) as f:
        file_content_string = f.read(MAX_CHARS)
        # After reading the first MAX_CHARS...
        if file_content_string(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'