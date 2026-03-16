

"""
Reads a text file and returns its content as a list of lines.
Removes empty lines and extra spaces
"""
def read_from_file(file_path):
    lines = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            lines.append(text)
    return lines
data_from_files = read_from_file(r"data\todo.txt")
for item in data_from_files:
    print(item)