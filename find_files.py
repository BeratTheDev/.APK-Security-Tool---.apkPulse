from pathlib import Path
from rich.console import Console
from rich.progress import Progress, BarColumn, TextColumn, TaskProgressColumn
import time

def find():
    console = Console(force_terminal=True)

    with Progress(
        TextColumn("[bold green]{task.description}"),
        BarColumn(complete_style="green"),
        TaskProgressColumn(),
        console=console,
    ) as progress:

        task = progress.add_task(
            "Scanning .apk files...",
            total=100
        )

        for i in range(100):
            time.sleep(0.03)
            progress.update(task, advance=1)

    home = Path.home() / "İndirilenler"

    apk_files = list(home.rglob("*.apk"))

    console.print("########################################")
    console.print(f"| Directory: {home} |")
    console.print(f"| Does it exist? : {home.exists()} |")
    console.print(f"| Is it a directory? : {home.is_dir()} |")
    console.print(f"| Directory name: {home.name} |")
    console.print(f"| Parent directory: {home.parent} |")
    console.print(f"| APK count: {len(apk_files)} |")
    console.print("########################################")

    for apk in apk_files:
        console.print(f"[bold green]APK Found:[/bold green] {apk.name}")
