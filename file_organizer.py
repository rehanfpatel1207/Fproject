from pathlib import Path

folder = Path.home() / "Documents" / "test_folder"
pdf_folder = folder / "PDFs"
pdf_folder.mkdir(exist_ok=True)

pdf_count = 0
jpg_count = 0

print("Looking in:", folder)

for file in folder.iterdir():
    if not file.is_file():
        continue

    if file.suffix.lower() == ".pdf":
        pdf_count += 1
        new_path = pdf_folder / file.name
        if new_path.exists():
            print("Skipped (already in PDFs):", file.name)
        else:
            file.rename(new_path)
            print("Moved:", file.name)
    elif file.suffix.lower() == ".jpg":
        jpg_count += 1

print(f"PDF files: {pdf_count}")
print(f"JPG files: {jpg_count}")
