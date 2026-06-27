import os

folder = input("Enter a list of folders by space: ").split() #convert to list

for folder in folder:

    try:
        files=os.listdir(folder)
    except FileNotFoundError:
        print(f'File is not present {folder}')
        break
    except PermissionError:
        print(f'You do not have access for this folder {folder}')
        
    print(f"===============Files in {folder}==============")
    
    for file in files:
        print(file)