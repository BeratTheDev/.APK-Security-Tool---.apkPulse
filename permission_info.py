import xml.etree.ElementTree as ET
from pathlib import Path

def load_permissions():

    base_path = Path(__file__).parent

    files = {
        "permissions.xml": "KNOWN",
        "install_time_permissions.xml": "NORMAL",
        "runtime_permissions.xml": "DANGEROUS",
        "special_permissions.xml": "SPECIAL",
        "system_permissions.xml": "SYSTEM",
        "deprecated_permissions.xml": "DEPRECATED"
    }

    database = {}

    for filename, category in files.items():
        tree = ET.parse(base_path / filename)
        root = tree.getroot()

        for item in root.iter("item"):
            permission = (item.text or "").strip()

            if permission:
                database[permission] = category
    return database
