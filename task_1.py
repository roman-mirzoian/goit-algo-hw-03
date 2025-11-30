import sys
from pathlib import Path
import shutil

def copy_files(source: Path, output: Path = Path("dist")): 
    try:
        for element in source.iterdir():
            output.mkdir(parents=True, exist_ok=True)

            if element.is_dir():
                copy_files(element, output)
                continue
            else:
                folder_name: Path = output  / element.suffix.lstrip('.')
                folder_name.mkdir(parents=True, exist_ok=True)
                try:
                    shutil.copy(element, folder_name)
                except Exception as e:
                    print(f"Error copying {element}: {e}")
    except PermissionError:
        print(f"Permission problem: {source}")
    except Exception as e:
        print(f"Error while reading {source}: {e}")


def main():
    if len(sys.argv) < 2:
        print("Please provide source directory path.")
        return
    
    source = Path(sys.argv[1])
    if not source.exists() or not source.is_dir():
        print("Source directory is not exist.")
        return

    if len(sys.argv) > 2:
        output = Path(sys.argv[2])
        copy_files(source, output)
    else:
        copy_files(source)


main()