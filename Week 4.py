filename = input("Enter the filename: ")
try:
    # Open and read the file
    with open(filename, "r") as infile:
        text = infile.read()

    # Modify the content (convert to uppercase)
    modified_text = text.upper()

    # Write to a new file
    new_filename = "modified_" + filename
    with open(new_filename, "w") as outfile:
        outfile.write(modified_text)

    print(f" The modified file is saved as '{new_filename}'")

except FileNotFoundError:
    print("❌ File not found. Please check the filename and try again.")
except Exception as e:
    print("❌ An error occurred:", e)
