
import os

def scan_folder(folder_path):

    if not os.path.isdir(folder_path):
        print("Invalid folder path!")
        return

    files = os.listdir(folder_path)

    print("\nFiles found:")

    for file in files:

        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):

            extension = os.path.splitext(file)[1].lower()

            print(f"{file} -> {extension}")


folder_path = input("Enter folder path: ")

scan_folder(folder_path)
