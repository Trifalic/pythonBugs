import os  # To interact with the directories

def count_words(file_path):
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return 0
    with open(file_path, "r") as f:
        data = f.read()
        words = data.split()  # better split
        return len(words)

files = ["notes.txt", "todo.txt", "missing.txt"]

for f in files:
    try:
        wc = count_words(f)
        print(f"File: {f} → Words: {wc}")
    except Exception as e:
        print(f"⚠️ Error in {f}: {e}")
