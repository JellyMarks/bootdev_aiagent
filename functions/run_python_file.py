import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments, relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to list file content from, relative to the working directory (default is the working directory itself)"
                ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to apply to the Python code being called.",
                items=types.Schema(
                    type=types.Type.STRING
                )
            )
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if not target_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", target_path]
    if args is not None:
        try:
            command.extend(args)
        except Exception as e:
            return f'Error: {e}'

    try:
        completed_process = subprocess.run(command, capture_output=True, timeout=30, text=True)
        parts = []
        if completed_process.returncode != 0:
            parts.append(f"Process exited with code {completed_process.returncode}")
        if completed_process.stdout == '' and completed_process.stderr == '':
            parts.append("No output produced")
        if completed_process.stdout != '':
            parts.append(f'STDOUT: {completed_process.stdout}')
        if completed_process.stderr != '':
            parts.append(f'STDERR: {completed_process.stderr}')
        return "\n".join(parts)
    except Exception as e:
        return f"Error: executing Python file: {e}"