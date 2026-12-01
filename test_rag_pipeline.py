
from io import BytesIO
from rag_pipeline import process_documents, retrieve_context


class UploadedPDF(BytesIO):
    def __init__(self, file_path):
        with open(file_path, "rb") as file:
            data = file.read()

        super().__init__(data)
        self.name = "sample.pdf"
        self.size = len(data)


uploaded_file = UploadedPDF("documents/sample.pdf")

index, metadata, total_chunks = process_documents([uploaded_file])

print("\n===== DOCUMENT PROCESSING =====")
print("Total chunks:", total_chunks)

question = "What is the minimum attendance required?"

context, results = retrieve_context(question, index, metadata)

print("\n===== RETRIEVED CONTEXT =====")
print(context)

print("\n===== RAG PIPELINE TEST COMPLETED =====")
