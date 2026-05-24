import os 
import shutil 

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Videos": [".mp4", ".mkv", ".flv", ".avi", ".mov"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Data": [".csv", ".json", ".xml"],
    "Others": []
}

def organize_files(directory):

    if not os.path.isdir(directory):
        print(f"Error {directory} is not a valid directory")
        return 
    
    for category in FILE_CATEGORIES:

        folder_path=os.path.join(directory,category)
        os.makedirs(folder_path,exist_ok=True)
        
    
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        file_moved = False

        for category, extensions in FILE_CATEGORIES.items():
            if any(filename.lower().endswith(ext) for ext in extensions):
                shutil.move(file_path, os.path.join(directory, category, filename))
                file_moved = True
                break

        if not file_moved:
            shutil.move(file_path, os.path.join(directory, "Others", filename))

    print(f"All files in the {directory} are successfully organized")


def main():

    path=input("Enter path of the directory")
    organize_files(path)


if __name__== "__main__":
    main()  

