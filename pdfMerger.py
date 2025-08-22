# BUGGED PDF MERGER
from pypdf import PdfMerger

def merge_pdfs(files, output):
    merger = PdfMerger()
    for pdf in files:
        merger.append(pdf)
    merger.write(output)
    merger.close()

if __name__ == "__main__":
    files = ["file1.pdf", "file2.pdf", "file3.pdf"]
    try:
        merge_pdfs(files, "merged.pdf")
        print("✅ Merged successfully into merged.pdf")
    except Exception as e:
        print(f"Error:{e}")
