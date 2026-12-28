from pathlib import Path

files = sorted(Path(".").glob("*.kl3"))

print("Total files:", len(files))
print("--------------------------")

for file_path in files:
    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    print(f"{file_path.name}: {len(lines)} lines")
