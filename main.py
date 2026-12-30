import shlex
from pathlib import Path
from DecompilerJADXtkinterVersion1 import JADXanalysis
from find_files import find
from scanner import scan_apk

def start():
    JADXanalysis()

apkPulse_command_list = {
    "--help": "Show the help menu.",
    "ls": "Show available APK files.",
    "scan <path>": "Scan an APK file.",
    ".apkSource": "APK source feature (not implemented yet).",
    "exit": "Exit apkPulse."
}


logo = r"""
    ⠀⠀⠀⠀⠀⠀⠀⣠⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣄⠀⠀⠀⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⠀⢰⢻⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡟⢇⠀⠀⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⠀⠸⡀⠑⢄⣀⡤⠤⠤⠤⠤⣀⡠⠞⠀⡞⠀⠀⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⠀⠀⣱⠊⠁⠀⠀⠀⠀⠀⠀⠀⠀⠑⢞⠀⠀⠀⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⢀⠞⠁⢰⡋⣣⠀⠀⠀⠀⠀⢰⠉⡆⠀⠑⡀⠀⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⡜⠀⠀⠀⠌⠁⠀⠀⠀⠀⠀⠀⠉⠀⠀⠀⢱⠀⠀⠀⠀⠀
    ⠀    ⠰⠧⠤⠬⠤⠤⠥⠤⠤⠤⠤⠤⠤⠥⠤⠤⠥⠬
             _      ____        _          
  __ _ _ __ | | __ |  _ \ _   _| |___  ___ 
 / _` | '_ \| |/ / | |_) | | | | / __|/ _ \
| (_| | |_) |   <  |  __/| |_| | \__ \  __/
 \__,_| .__/|_|\_\ |_|    \__,_|_|___/\___|
(_)   |_| 𝟭.𝟬.𝟳 - 𝙂𝙚𝙩 𝙙𝙚𝙚𝙥 𝙞𝙣𝙩𝙤 𝙖𝙣𝙙𝙧𝙤𝙞𝙙 𝙖𝙥𝙥𝙨

Disclaimer: Enter the APK file path when scanning.
"""


def show_help():
    print("\n.apkPulse available commands:\n")

    for command, description in apkPulse_command_list.items():
        print(f"{command:<15} - {description}")

    print()


print(logo)


while True:

    command = input(".apkPulse(1.0.7)#: ")

    if not command.strip():
        continue

    try:
        commands = shlex.split(command)

    except ValueError:
        print("Error: Invalid command syntax.")
        continue

    action = commands[0]

    if action == "ls":
        find()

    elif action == "scan":

        if len(commands) < 2:
            print("Usage: scan <apk_path>")
            continue

        directory = Path(" ".join(commands[1:])).expanduser()

        if not directory.exists():
            print("Error: APK file not found.")

        elif not directory.is_file():
            print("Error: The specified path is not a file.")

        elif directory.suffix.lower() != ".apk":
            print("Error: Please select a valid APK file.")

        else:
            scan_apk(str(directory))

    elif action == "--help":
        show_help()

    elif action == ".apkSource":
        start()

    elif action in ("exit", "quit"):
        print("Exiting apkPulse...")
        break

    else:
        print(
            "Error: Command not found. "
            "Type --help to see available commands."
        )
