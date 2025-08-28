
def process_file():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, "r") as f:
            content = f.read()
        print("\n File read successfully!")
        modified_content = content.upper()
        output_file = input("Enter the name for the new file: ")

        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f" Modified content written to '{output_file}'")

    except FileNotFoundError:
        print(f" Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f" Error: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")
process_file()
