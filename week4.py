def file_read_write():
    # Ask the user for a filename
    filename = input("Enter the filename to read: ")

    try:
        # Try opening the file for reading
        with open(filename, "r") as file:
            content = file.read()

        # Modify the content (example: make it uppercase)
        modified_content = content.upper()

        # Create a new file with modified content
        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"Successfully created '{new_filename}' with modified content.")

    except FileNotFoundError:
        print(" Error: The file does not exist.")
    except PermissionError:
        print(" Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


# Run the function
file_read_write()
