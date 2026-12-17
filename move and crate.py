import os
file_name = input("Enter the name of the file you want to move: ")   
action = input("Enter the action you want to perform (move or create): ")
if action.lower() == "move":
    destination = input("Enter the destination path: ")
    try:
        os.makedirs(destination, exist_ok=True)
        final_path = os.path.join(destination, os.path.basename(file_name))
        os.rename(file_name, final_path)
        print(f"The file has been moved to {destination}.")
    except OSError as e:
        print(f"Could not move the file: {e}")
elif action.lower() == "create":
    folder = input("Enter the name of the folder you want to create: ")
    try:
        os.makedirs(folder, exist_ok=True)
        print(f"The folder '{folder}' has been created.")
        move_there = input("Do you want to move the file to this folder? (y/n): ")
        if move_there.lower() == "y":
            final_path = os.path.join(folder, os.path.basename(file_name))
            os.rename(file_name, final_path)
            print(f"The file has been moved to '{folder}'.")
    except OSError as e:
        print(f"Could not complete the operation: {e}")