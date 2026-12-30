from pathlib import Path

def find_source_files(output_directory):
    source_path = Path(output_directory) / "sources"

    output_directory = Path.home() / "İndirilenler" / "apkPulse-test"

    java_files = find_source_files(output_directory)

    if not source_path.is_dir():
        return []

    return list(source_path.rglob("*.java"))