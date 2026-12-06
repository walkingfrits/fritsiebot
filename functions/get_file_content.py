import os
import io
from constants import MAX_CHARS


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "reads a specified file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to read a specified file from, relative to the working directory",
                },
                "working_directory": {
                    "type": "string",
                    "description": "Directory path of your working directory",
                },
            },
        },
    },
}


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
            # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if valid_target_file == False:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        elif os.path.isfile(target_file) == False:
            raise Exception(f'Error: File not found or is not a regular file: "{file_path}"')
        else:
            with open(target_file, "r") as f:
                content = f.read()
            # After reading the first MAX_CHARS...
                if len(content) > MAX_CHARS:
                    content = content[:MAX_CHARS]
                    content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            print(content)
            return content
    except Exception as e:
        print(e)