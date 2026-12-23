import getpass
import logging
import os
import platform
import shutil

import psutil


logging.basicConfig(
    filename="monitor.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def prompt_choice(prompt, choices):
    while True:
        choice = input(f"\n{prompt}\nChoose {', '.join(choices)}: ").strip()
        if choice in choices:
            return choice
        print(f"Please enter one of: {', '.join(choices)}.")


def prompt_yes_no(prompt):
    while True:
        answer = input(f"\n{prompt} (y/n): ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please answer 'y' or 'n'.")


def system_info():
    logging.info("Getting system information...")
    os_name = platform.system()
    pwd = os.getcwd()
    username = getpass.getuser()
    hostname = platform.node()
    python_version = platform.python_version()

    print("\n" + "=" * 10 + " System Information " + "=" * 10)
    print(f"""
  Operating System : {os_name}
  Hostname         : {hostname}
  Username         : {username}
  Current Directory: {pwd}
  Python Version   : {python_version}
""")
    print("=" * 40)
    logging.info("System information collection completed.")


def resource_info():
    logging.info("Getting resource information...")
    du_info = shutil.disk_usage("/")
    du_total = du_info.total / 1024 ** 2
    du_free = du_info.free / 1024 ** 2

    ram_info = psutil.virtual_memory()
    ram_usage = f"{ram_info.percent}%"
    ram_total = ram_info.total / 1024 ** 3
    ram_available = ram_info.available / 1024 ** 3

    print("\n" + "=" * 10 + " Resource Information " + "=" * 10)
    print(f"""
  Total RAM        : {ram_total:.2f} GB
  Available RAM    : {ram_available:.2f} GB
  RAM Used         : {ram_usage}
  Total Disk       : {du_total:.2f} MB / {du_total / 1024:.2f} GB
  Free Disk        : {du_free:.2f} MB / {du_free / 1024:.2f} GB
""")
    print("=" * 40)
    logging.info("Resource information collection completed.")


def process_info():
    logging.info("Getting process information...")
    print("\n" + "=" * 10 + " Process Information " + "=" * 10)
    print(f"{'PID':<8}{'Process Name':<30}{'Status'}")
    print("-" * 50)

    for process_id in psutil.pids():
        try:
            process = psutil.Process(process_id)
            print(f"{process.pid:<8}{process.name():<30}{process.status()}")
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    print("=" * 50)

    while prompt_yes_no("Would you like to search for a running process?"):
        search_option = prompt_choice(
            "How would you like to search?",
            ["name", "pid", "cancel"],
        )

        if search_option == "cancel":
            break
        if search_option == "name":
            search_name = input("\nEnter part or all of the process name: ").strip()
            if not search_name:
                print("Process name cannot be empty.")
                continue

            matches = []
            for process_id in psutil.pids():
                try:
                    process = psutil.Process(process_id)
                    if search_name.lower() in process.name().lower():
                        matches.append((process.pid, process.name(), process.status()))
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    continue

            if matches:
                print("\nMatching processes:")
                for pid, name, status in matches:
                    print(f"  PID {pid}: {name} ({status})")
            else:
                print(f"No running process matched '{search_name}'.")
        else:
            pid_text = input("\nEnter the process ID (for example, 1234): ").strip()
            try:
                search_pid = int(pid_text)
                process = psutil.Process(search_pid)
                print(
                    f"\nProcess found: {process.name()} "
                    f"(PID {process.pid}, status: {process.status()})"
                )
            except ValueError:
                print("The process ID must contain numbers only.")
            except psutil.NoSuchProcess:
                print(f"No running process was found with PID {pid_text}.")
            except psutil.AccessDenied:
                print("Access to that process was denied.")
            except psutil.ZombieProcess:
                print(f"PID {pid_text} belongs to a zombie process.")

    logging.info("Process information collection completed.")


def filesystem_inspection():
    logging.info("Inspecting filesystem...")
    print("\n" + "=" * 10 + " Filesystem Inspection " + "=" * 10)
    print("""
  1 - List files in a directory
  2 - Separate files from subdirectories
  3 - Display a file's size
  4 - Check whether a path exists
  5 - Display a path's absolute location
""")
    print("=" * 40)

    choice = prompt_choice(
        "What would you like to inspect?",
        ["1", "2", "3", "4", "5"],
    )

    if choice == "1":
        directory = input("\nEnter the directory to list (for example, /tmp): ").strip()
        try:
            entries = os.listdir(directory)
            print(f"\nContents of '{directory}':")
            for entry in entries:
                print(f"  {entry}")
        except FileNotFoundError:
            print(f"No directory was found at '{directory}'.")
        except NotADirectoryError:
            print(f"'{directory}' is a file, not a directory.")
        except PermissionError:
            print(f"Permission to read '{directory}' was denied.")

    elif choice == "2":
        directory = input("\nEnter the directory to inspect: ").strip()
        try:
            files = []
            directories = []
            for entry in os.listdir(directory):
                path = os.path.join(directory, entry)
                if os.path.isfile(path):
                    files.append(entry)
                elif os.path.isdir(path):
                    directories.append(entry)

            print(f"\nFiles in '{directory}':")
            print("  " + (", ".join(files) if files else "(none)"))
            print(f"\nSubdirectories in '{directory}':")
            print("  " + (", ".join(directories) if directories else "(none)"))
        except FileNotFoundError:
            print(f"No directory was found at '{directory}'.")
        except NotADirectoryError:
            print(f"'{directory}' is a file, not a directory.")
        except PermissionError:
            print(f"Permission to read '{directory}' was denied.")

    elif choice == "3":
        while True:
            path = input("\nEnter the file path to inspect: ").strip()
            try:
                file_size = os.path.getsize(path)
                print(f"\n'{path}' is {file_size:,} bytes.")
                break
            except FileNotFoundError:
                print(f"No file was found at '{path}'.")
                if not prompt_yes_no("Would you like to try another path?"):
                    return
            except IsADirectoryError:
                print(f"'{path}' is a directory, not a file.")
                if not prompt_yes_no("Would you like to try another path?"):
                    return

        if prompt_yes_no("Would you like to convert this size to another unit?"):
            unit = prompt_choice(
                "Choose a unit:",
                ["GB", "MB", "KB"],
            )
            divisors = {"GB": 1024 ** 3, "MB": 1024 ** 2, "KB": 1024}
            print(f"Size: {file_size / divisors[unit]:.2f} {unit}")

    elif choice == "4":
        path = input("\nEnter the path to check: ").strip()
        if os.path.exists(path):
            kind = "directory" if os.path.isdir(path) else "file"
            print(f"'{path}' exists and is a {kind}.")
        else:
            print(f"No file or directory exists at '{path}'.")

    elif choice == "5":
        path = input("\nEnter the path to resolve: ").strip()
        absolute_path = os.path.abspath(path)
        if os.path.exists(absolute_path):
            print(f"Absolute path: {absolute_path}")
        else:
            print(f"The absolute path is {absolute_path}, but that path does not exist.")

    logging.info("Filesystem inspection completed.")


def menu():
    print("\n" + "=" * 10 + " System Monitor " + "=" * 10)
    print("""
  1 - View system information
  2 - View resource usage
  3 - Inspect running processes
  4 - Inspect the filesystem
  0 - Exit
""")
    print("=" * 40)

    while True:
        choice = prompt_choice(
            "What would you like to do?",
            ["1", "2", "3", "4", "0"],
        )

        if choice == "1":
            system_info()
        elif choice == "2":
            resource_info()
        elif choice == "3":
            process_info()
        elif choice == "4":
            filesystem_inspection()
        else:
            print("\nThanks for using System Monitor. Goodbye!")
            break


if __name__ == "__main__":
    menu()
