
from io import BytesIO

from document_loader import extract_text_from_pdf
from text_splitter import split_documents


class UploadedPDF(BytesIO):
    def __init__(self, file_path):
        with open(file_path, "rb") as file:
            data = file.read()

        super().__init__(data)
        self.name = "sample.pdf"
        self.size = len(data)


uploaded_file = UploadedPDF("documents/sample.pdf")

documents = extract_text_from_pdf([uploaded_file])

print("Extracted pages:", len(documents))

if documents:
    chunks = split_documents(documents)

    print("Total chunks:", len(chunks))

    for i, chunk in enumerate(chunks, start=1):
        print("\nChunk:", i)
        print("Source:", chunk["metadata"]["source"])
        print("Page:", chunk["metadata"]["page"])
        print("Content:", chunk["content"])
else:
    print("PDF text extraction failed or no readable text found.")
