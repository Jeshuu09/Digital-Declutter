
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

            category = get_file_category(extension)
            print(f"{file} -> {category}")


folder_path = input("Enter folder path: ")

scan_folder(folder_path)
file_categories = { 
    "Images": [".jpg", ".jpeg", ".png"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Audio": [".mp3", ".wav"],
    "Code": [".py", ".java"]
}

def get_file_category(file_extension):
    for category, extensions in file_categories.items():
        if file_extension in extensions:
            return category

    return "Others"


