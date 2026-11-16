import os
import sys

root_dir = "/var/log/SysAdmin-Logs"
files = ["updates.log", "install.log", "users.log", "security.log", "network.log", "firewall.log", "package.log", "misc.log"]

def checkRoot():
    if os.getuid() != 0:
        print("This sript must be run as root", file=sys.stderr)
        sys.exit(1)

def validate_rootDir(path):
    if not os.path.exists(path):
        print("Root path does not exist")
        print("Creating path")
        try:
            os.makedirs(path)
            print(f"{path} had been created")
        except Exception as e:
            print(f"An error has occured: {e}")
    else:
        print(f"{path} already exists")

def validate_file(path, files):
    for i in files:
        file_path = os.path.join(path, i)
        if not os.path.isfile(file_path):
            print(f"Log file {i} does not exist")
            print(f"Creating file {i}")
            try:
                with open(file_path, "x") as f:
                    f.write(f"{i} ceated")
                print(f"Created: {i}")
            except FileExistsError:
                print(f"{i} already exits.")
            except Exception as e:
                print(f"An error has occured: {e}")


checkRoot()
validate_rootDir(root_dir)
validate_file(root_dir, files)
