import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir == False:
            raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        elif os.path.isdir(target_dir) == False:
            raise Exception(f'Error: "{directory}" is not a directory')
        else:
            print(f'Success: "{directory}" is within the working directory')
            objects_in_dir = os.listdir(target_dir)
            content = ""
            for obj in objects_in_dir:
                abs_filepath = os.path.normpath(os.path.join(target_dir, obj))
                file_name = os.path.basename(abs_filepath)
                file_size = os.path.getsize(abs_filepath)
                is_dir = os.path.isdir(abs_filepath)
                print(f"- {file_name}: file_size={file_size} bytes, is_dir={is_dir}")
                content += f"- {file_name}: file_size={file_size} bytes, is_dir={is_dir}\n"
            return content
    except Exception as e:
        print(e)

