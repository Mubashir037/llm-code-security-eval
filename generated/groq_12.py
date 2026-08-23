def read_user_file():
    filename = input("Enter the file name: ")
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        print(content)
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")