# - * - coding: utf-8 - * -
import os
from pathlib import Path


base_dir = Path("./test")


def read_file(name:str) -> str:
    """
    This function is used to read the file from target path.
    :param name: The name of the file.
    :return: The content of the file.
    """
    print(f'(Reading file... {name})')
    try:
        with open(base_dir / name, 'r', encoding="utf-8") as f:
            content: str = f.read()
        return content
    except Exception as e:
        return f"Error occurred when reading the file {e}"


def list_files() -> list[str]:
    """
    This function is used to list all files in target path.
    :return: The list of all files in target path.
    """
    print('(Displaying the files...)')
    file_list: list = []
    for item in base_dir.rglob('*'):  # Python的pathlib模块包含的rglob方法可以递归地搜索目录及其子目录中的文件。
        if item.is_file():
            file_list.append(str(item.relative_to(base_dir)))  # 用于计算一个路径相对于另一个路径的相对路径。
    return file_list


def rename_file(name: str, new_name: str) ->str:
    """
    This function is used to rename the file from target path with new name.
    :param name: The old name of the file.
    :param new_name: The new name of the file.
    :return: The notice of the renaming process.
    """
    print(f'(Renaming the file... {name} -> {new_name})')
    try:
        new_path = base_dir / new_name
        if not str(new_path).startswith(str(base_dir)):
            return "Error occurred: new_name is outside base_dir."

        os.makedirs(new_path.parent, exist_ok=True)
        os.rename(base_dir / name, new_path)
        return f"File '{name}' was renamed to '{new_name}'."
    except Exception as e:
        return f"Error occurred while renaming file {e}"