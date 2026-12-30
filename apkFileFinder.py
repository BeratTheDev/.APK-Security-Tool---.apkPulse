import pathlib


def search(directory_path):
    target = pathlib.Path(directory_path).expanduser()

    if not target.is_dir():
        return []

    result = list(target.glob("*.apk"))

    return result