# • Ask the user for a file name (e.g., "report.pdf", "script.py", "photo.JPG"). Print whether it is a Python file, PDF document, Image file (.jpg or .png), or Unsupported file. Make sure it works even if the user types uppercase extensions like .PY.

# • Key Methods: .strip(), .lower(), .endswith()


file_name: str = input("Enter file name: ").strip().lower()

if file_name == ".env":
    print("Environment configuration file")
elif file_name.endswith(".py") and len(file_name) > 3:
    print("Python file")
elif file_name.endswith((".jpg", ".png")) and len(file_name) > 4:
    print("Image file")
elif file_name.endswith(".pdf") and len(file_name) > 4:
    print("PDF document")
else:
    print("Unsupported file")
