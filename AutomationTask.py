import os
import shutil

folder_path = input("Enter folder path to organize: ")

if not os.path.exists(folder_path):
    print("Folder does not exist!")
    exit()


for file in os.listdir(folder_path):

    file_path = os.path.join(folder_path, file)

    if os.path.isdir(file_path):
        continue


    file_extension = file.split('.')[-1].lower()


    new_folder_name = file_extension.upper() + "_Files"
    new_folder_path = os.path.join(folder_path, new_folder_name)


    if not os.path.exists(new_folder_path):
        os.makedirs(new_folder_path)

    
    shutil.move(file_path, os.path.join(new_folder_path, file))

print("Files organized successfully!")
