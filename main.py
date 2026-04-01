from pathlib import Path

def readfileandfolder():
    """Lists all files and folders in the current directory."""
    path = Path('.')
    # We filter to show only .txt files or others, excluding the script itself if you like
    items = list(path.glob('*')) 
    
    if not items:
        print("\n--- The directory is empty ---")
        return []
    
    print("\n--- Current Files/Folders ---")
    for i, item in enumerate(items):
        print(f"{i+1} : {item}")
    return items

def createfile():
    try:
        # .strip() removes accidental spaces at the start or end
        name = input("Enter the name of the file to create: ").strip()
        if not name:
            print("Error: Filename cannot be empty.")
            return

        p = Path(name)
        if not p.exists():
            data = input("What do you want to write in this file? ")
            # This creates the file and writes the data
            p.write_text(data)
            print(f"Success: '{name}' has been created.")
        else:
            print(f"Note: '{name}' already exists.")
    except Exception as err:
        print(f"Error: An error occurred: {err}")

def read_file_content():
    try:
        readfileandfolder()
        name = input("\nEnter the exact filename to read: ").strip()
        p = Path(name)
        
        if p.is_file():
            content = p.read_text()
            print(f"\n--- Content of {name} ---")
            print(content if content else "(File is empty)")
        else:
            print(f"Error: '{name}' does not exist in this folder.")
    except Exception as err:
        print(f"Error: {err}")

def update_file():
    try:
        readfileandfolder()
        name = input("\nEnter filename to update: ").strip()
        p = Path(name)
        
        if p.is_file():
            print("1. Overwrite (Replace everything)")
            print("2. Append (Add to the end)")
            mode = input("Choose mode (1/2): ")
            
            data = input("Enter the new text: ")
            if mode == '1':
                p.write_text(data)
            else:
                # Appending requires opening the file in 'a' mode
                with p.open("a") as f:
                    f.write("\n" + data)
            print("Success: File updated successfully.")
        else:
            print(f"Error: '{name}' not found.")
    except Exception as err:
        print(f"Error: {err}")

def delete_file():
    try:
        readfileandfolder()
        name = input("\nEnter filename to delete: ").strip()
        p = Path(name)
        
        if p.exists():
            confirm = input(f"Are you sure you want to delete {name}? (y/n): ")
            if confirm.lower() == 'y':
                p.unlink() 
                print(f"Done: '{name}' deleted.")
        else:
            print(f"Error: '{name}' not found.")
    except Exception as err:
        print(f"Error: {err}")

# --- Main Program Loop ---
while True:
    print("\n" + "="*25)
    print("  FILE MANAGEMENT SYSTEM")
    print("="*25)
    print("1. Create a file")
    print("2. Read a file")
    print("3. Update a file")
    print("4. Delete a file")
    print("5. Exit")

    try:
        user_input = input("\nPlease select an option: ").strip()
        if user_input == '1':
            createfile()
        elif user_input == '2':
            read_file_content()
        elif user_input == '3':
            update_file()
        elif user_input == '4':
            delete_file()
        elif user_input == '5':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")
    except Exception as e:
        print(f"Error: An unexpected error occurred: {e}")