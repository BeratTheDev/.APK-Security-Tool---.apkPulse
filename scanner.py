from loguru import logger
logger.remove()
from androguard.core.apk import APK
from find_files import find
from permission_info import load_permissions
from rich.console import Console
from rich.table import Table

console = Console()

def scan_apk(apk_path):
    app = APK(apk_path)

    database = load_permissions()

    version = app.get_androidversion_name()
    package = app.get_package()
    activities = app.get_activities()
    permissions = app.get_permissions()

    print(".apk version:", version)
    print(".apk package:", package)
    print(".apk activity: ", activities)

    table = Table(title=".APK permissions", border_style="bright_blue")

    table.add_column("Permission", style="cyan")
    table.add_column("Description", style="cyan")

    for permission in permissions:
        category = database.get(permission, "UNKNOWN")
        table.add_row(permission, category)

    console.print(table)
