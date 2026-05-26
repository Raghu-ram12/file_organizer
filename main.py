import os 
import shutil 
from tkinter import *
from tkinter import filedialog

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Videos": [".mp4", ".mkv", ".flv", ".avi", ".mov"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Data": [".csv", ".json", ".xml"],
    "Others": []
}
directory=""
def organize_files():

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


def select_directory():
    path=filedialog.askdirectory()

    if path :
        global directory
        directory=path 
    else:
        print("No directory is selected")


root=Tk()

root.title("File Organizer")
select=Button(root,text="select file",command=select_directory)
select.pack()
organize=Button(root,text="Organize",command=organize_files)
organize.pack()

root.mainloop()




