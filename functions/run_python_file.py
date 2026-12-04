import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
            # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if valid_target_file == False:
            raise Exception(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        elif os.path.isfile(target_file) == False:
            raise Exception(f'Error: "{file_path}" does not exist or is not a regular file')
        tup_file_fath = os.path.splitext(file_path)
        if tup_file_fath[1] != ".py":
            raise Exception(f'Error: "{file_path}" is not a Python file')
        else:
            try:
                command = ["python", target_file]
                if type(args) is list:
                    command.extend(args)
                output = ""
                test = subprocess.run(command, text=True, timeout=30, capture_output=True)
                if test.returncode != 0:
                    output += f"process exited with code {test.returncode}"
                elif len(test.stdout) == 0 and len(test.stderr) == 0:
                    output += "No output produced"
                elif len(test.stdout) > 0:
                    output += f'STDOUT: {test.stdout}'
                elif len(test.stderr) > 0:
                    output += f'STDERR: {test.stderr}'
                print(output)
                return output
            except Exception as e:
                raise Exception(f"Error: executing Python file: {e}")
    except Exception as error:
        print(error)