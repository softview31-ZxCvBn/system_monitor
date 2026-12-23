import os
import getpass
import platform
import shutil
import psutil
import logging

# Logging
logging.basicConfig(filename="monitor.log",
                    level=logging.DEBUG,
                    format="%(asctime)s - %(levelname)s - %(message)s")

def system_info():
    logging.info("Getting system information...")
    # System Information
    os_name = platform.system()
    pwd = os.getcwd()
    username = getpass.getuser()
    hostname = platform.node()
    python_version = platform.python_version()

    # Display
    print("-" * 10, "System Information", "=" * 10) # Starting line
    print(f"""
    1. Operating System : {os_name}
    2. Hostname         : {hostname}
    3. Username         : {username}
    4. Current Directory: {pwd}
    5. Python Version   : {python_version}""")
    print("=" * 40) # Ending line
    logging.info("System information collecting... Done")



def resource_info():
    logging.info("Getting resource information...")
    # Disk Information
    du_info = shutil.disk_usage("/")
    du_total = du_info[0] / 1024 ** 2 # convert to megabyte
    du_free = du_info[2] / 1024 ** 2

    # RAM Information
    ram_info = psutil.virtual_memory()
    ram_usage = f'{ram_info[2]}%'
    ram_total = ram_info[0]  / 1024 ** 3
    ram_available = ram_info[1] / 1024 ** 3

    # Display
    print("=" * 10, "Resource Information", "=" * 10)
    print(f"""
    1. Total RAM        : {ram_total:.2f} GB
    2. Available RAM    : {ram_available:.2f} GB
    3. RAM Used         : {ram_usage}
    4. Total Disk       : {du_total:.2f} MB / {du_total/1024:.2f} GB
    5. Free             : {du_free:.2f} MB / {du_free/1024:.2f} GB""")
    print("=" * 40)
    logging.info("Resource information collecting... Done")





def process_info():
    logging.info("Getting process information...")
    pids = psutil.pids()
    print("=" * 10, "Process Information", "=" * 10)
    print("PID\tProcess Name\tStatus")
    print("-" * 30)
    for processes in pids:
        p = psutil.Process(processes)
        process_name = p.name()
        process_id = p.pid
        process_status = p.status()
        print(f"{process_id}\t{process_name}\t\t{process_status}")
    print("=" * 30, "\n")
    while True:
        search_process = input("Do you wish to search any process? (y/n) : ").lower()
        if search_process == "y":
            print("1. search by name\n2. search by pid")
            search_option = input("enter your choice : ")
            if search_option == '1':
                try:
                    search_name = input("enter process name : ")
                    for i in pids:
                        if search_name in psutil.Process(i).name():
                            print(f"\nProcess ID found : {i}\n")
                except psutil.NoSuchProcess:
                    print("Mo such process found")
                except psutil.AccessDenied:
                    print("Unable to search. Access Denied")
            elif search_option == '2':
                try:
                    search_pid = int(input("enter process id : "))
                    print(f"\nProcess name found : {psutil.Process(search_pid).name()}\n")
                except ValueError:
                    print("Must be int/numbers only.")
                except psutil.NoSuchProcess:
                    print(f"No such process Pid found (pid={search_pid})")
                except psutil.AccessDenied:
                    print("Unable to search. Access denied.")
            else:
                print("Invalid choice.")
        else:
            break

    print("=" * 40)
    logging.info("Process information collecting... Done")




def filesystem_inspection():
    logging.info("Inspecting Filesystem...")
    # Display
    print("=" * 10, "Filesystem Management", "=" * 10)
    print("""
    1. List specific directory files
    2. Identify files and directories
    3. Display file size
    4. Check whether file exists
    5. Display file's absolute path
    """)
    print("=" * 40)

    # User I/O
    choice = input("enter your choice : ")

    # Option 1
    if choice == "1":
        try:
            dir_to_list = input("enter directory : ")
            list_dir_output = os.listdir(dir_to_list)
            print(f"\nShowing {dir_to_list} directory contents :\n")
            for j in list_dir_output:
                print(j)
            print("")
        except FileNotFoundError:
            print(f"No such file or directory: '{dir_to_list}'")

    # Option 2
    elif choice == "2":
        file = []
        directory = []
        try:
            get_dir = input("enter the directory : ")
            for k in os.listdir(get_dir):
                path = os.path.join(get_dir, k)
                if os.path.isfile(path):
                    file.append(k)
                elif os.path.isdir(path):
                    directory.append(k)
                else:
                    print(f"{k} : seems it isn't a file or directory")
            print("\nListing files for :", get_dir, "\n")                                     for f in file:                                                                        print(f, end=', ')
                print("")
            print("Listing directories for :", get_dir, "\n")
            for d in directory:
                print(d, end=', ')
        except FileNotFoundError:
            print(f"No such file or directory: '{get_dir}'")

    # Option 3
    elif choice == "3":
        while True:
            try:
                get_path = input("enter filepath : ")
                file_size = os.path.getsize(get_path)
                print(f"{get_path} file size : {file_size} bytes")
                break
            except FileNotFoundError:
                print(f"No such file found '{get_path}'")
                continue
        convert_ask = input("do you wish to convert bytes to bigger units? (y/n) : ").lower()
        if convert_ask == "y":
            get_unit = input("Convert to G(B), M(B), K(B) : ")
            if get_unit == "G":
                print(f"{file_size / 1024 ** 3:.2f} GB")
            elif get_unit == "M":
                print(f"{file_size / 1024 ** 2:.2f} MB")
            elif get_unit == "K":
                print(f"{file_size / 1024:.2f} KB")
            else:
                print("Invalid input.")
        elif convert_ask == "n":
            print("")
        else:
            print("Invalid Choice.")

    # Option 4
    elif choice == "4":
        get_path = input("enter filepath : ")
        if os.path.exists(get_path):
            print(f"filepath : {get_path} exists.")
        else:
            print(f"filepath : {get_path} doesn't exist.")

    # Option 5
    elif choice == "5":
        get_path = input("enter filepath : ")
        absolute_path = os.path.abspath(get_path)
        if os.path.exists(absolute_path):
            print(f"Absolute path found : {absolute_path}")
        else:
            print("Absolute path not found")
    else:
        print("Invalid Choice")
        filesystem_inspection()
    logging.info("Inspecting filesystem... Done")



def menu():
    # Display
    print("=" * 10, "System Monitor", "=" * 10)
    print("""
    1: SYSTEM INFORMATION
    2: RESOURCE INFORMATION
    3: PROCESS INFORMATION
    4: FILESYSTEM INSPECTION
    0: EXIT 
    """)

    # Executing function by user's choice
    while True:
        user_choice = input("enter your choice : ")

        if user_choice == "1":
            system_info()
        elif user_choice == "2":
            resource_info()
        elif user_choice == "3":
            process_info()
        elif user_choice == "4":
            filesystem_inspection()
        elif user_choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid choice")
menu()
