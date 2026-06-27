import os 

def list_files_in_folder(folder):
    try:
        files=os.listdir(folder)
        return files, None
    except FileNotFoundError:
        return None, "File is not present {folder}"
    except PermissionError:
        return None, "You do not have access for this folder"

def main():

    folder_paths = input("Enter a list of folders by space: ").split()

    for folder_path in folder_paths:
        files, error_message = list_files_in_folder(folder_path)
        if files:
            print(f'files in {folder_path}')
            for file in files:
                print(file)
        else:
            print(f'Error in folder path {folder_path}:{error_message}')

if __name__=="__main__":
    main()