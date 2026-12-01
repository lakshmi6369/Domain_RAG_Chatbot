
from document_loader import extract_text_from_pdf
from io import BytesIO
import os


class TestUploadedFile:
    def __init__(self, file_path):
        self.name = os.path.basename(file_path)

        with open(file_path, "rb") as file:
            self.data = file.read()

        self.size = len(self.data)
        self.stream = BytesIO(self.data)

    def read(self, *args):
        return self.stream.read(*args)

    def seek(self, *args):
        return self.stream.seek(*args)

    def tell(self):
        return self.stream.tell()


pdf_file = TestUploadedFile("documents/sample.pdf")

result = extract_text_from_pdf([pdf_file])

print("\n===== PDF EXTRACTION RESULT =====\n")

if result:
    for item in result:
        print("Document:", item["metadata"]["source"])
        print("Page:", item["metadata"]["page"])
        print("Content:", item["content"][:300])
        print("--------------------------------")
else:
    print("No readable text found in the PDF.")
