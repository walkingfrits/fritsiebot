import os


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "writes a specified content to a file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to write specified content to, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "the content that should written to a specified file path",
                },
                "working_directory": {
                    "type": "string",
                    "description": "Directory path of your working directory",
                },
            },
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
            # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if valid_target_file == False:
            raise Exception(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        elif os.path.isdir(target_file) == True:
            raise Exception(f'Error: Cannot write to "{file_path}" as it is a directory')
        else:
            os.makedirs(os.path.dirname(target_file), exist_ok=True)
            with open(target_file, "w") as f:
                content = f.write(content)
            print(f'Successfully wrote to "{file_path}" ({content} characters written)')
            return f'Successfully wrote to "{file_path}" ({content} characters written)'

    except Exception as e:
        print(e)