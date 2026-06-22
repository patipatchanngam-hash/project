import os

folder_path = "yee"

output_file = "look.txt"

with open(output_file, "w", encoding="utf-8") as outfile:
    filenames = sorted(os.listdir(folder_path))
    for filename in filenames:
        if filename.endswith(".txt"):
            with open(os.path.join(folder_path, filename), "r", encoding="utf-8") as infile:
                outfile.write(infile.read().strip() + "\n")