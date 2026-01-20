# Access Modes Demo

# Write mode (w) – creates file / overwrites
file = open("sample.txt", "w")
file.write("Hello, this is File Handling in Python.\n")
file.close()

# Append mode (a) – adds content
file = open("sample.txt", "a")
file.write("This line is added using append mode.\n")
file.close()

# Read mode (r)
file = open("sample.txt", "r")
content = file.read()
print("File Content:\n", content)
file.close()
