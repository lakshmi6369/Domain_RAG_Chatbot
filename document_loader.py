
from pypdf import PdfReader

MAX_FILE_SIZE_MB = 20


def extract_text_from_pdf(uploaded_files):

    documents = []

    for pdf_file in uploaded_files:

        try:
            # Validate file type
            if not pdf_file.name.lower().endswith(".pdf"):
                raise ValueError("Only PDF files are allowed.")

            # Validate file size
            if pdf_file.size > MAX_FILE_SIZE_MB * 1024 * 1024:
                raise ValueError("PDF file size exceeds 20 MB.")

            # Read PDF
            reader = PdfReader(pdf_file)

            # Extract text page by page
            for page_number, page in enumerate(reader.pages, start=1):

                text = page.extract_text() or ""

                if text.strip():

                    documents.append({
                        "content": text.strip(),
                        "metadata": {
                            "source": pdf_file.name,
                            "page": page_number
                        }
                    })

        except Exception as error:
            print(f"Error reading {pdf_file.name}: {error}")

    return documents
