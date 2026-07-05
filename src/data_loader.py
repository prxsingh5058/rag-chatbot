from pathlib import Path
from typing import List, Any

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    CSVLoader,
    Docx2txtLoader,
    JSONLoader,
)
from langchain_community.document_loaders.excel import UnstructuredExcelLoader


def load_all_documents(data_dir: str) -> List[Any]:
    """
    Load all supported files from the data directory and convert
    to LangChain document structures.

    Supported: PDF, TXT, CSV, Excel, Word, JSON
    """

    # Use project root data folder
    data_path = Path(data_dir).resolve()
    print(f"[DEBUG] Data path: {data_path}")

    documents = []

    # PDF files
    pdf_files = list(data_path.glob("**/*.pdf"))
    print(
        f"[DEBUG] Found {len(pdf_files)} PDF files: "
        f"{[str(f) for f in pdf_files]}"
    )

    for pdf_file in pdf_files:
        print(f"[DEBUG] Loading PDF: {pdf_file}")

        try:
            loader = PyPDFLoader(str(pdf_file))
            loaded = loader.load()

            print(
                f"[DEBUG] Loaded {len(loaded)} PDF docs "
                f"from {pdf_file}"
            )

            documents.extend(loaded)

        except Exception as e:
            print(
                f"[ERROR] Failed to load PDF "
                f"{pdf_file}: {e}"
            )
    return documents
        
    # TXT files
    txt_files = list(data_path.glob("**/*.txt"))
    print(
        f"[DEBUG] Found {len(txt_files)} TXT files: "
        f"{[str(f) for f in txt_files]}"
    )

    for txt_file in txt_files:
        print(f"[DEBUG] Loading TXT: {txt_file}")

        try:
            loader = TextLoader(str(txt_file), encoding="utf-8")
            loaded = loader.load()

            print(
                f"[DEBUG] Loaded {len(loaded)} TXT docs "
                f"from {txt_file}"
            )

            documents.extend(loaded)

        except Exception as e:
            print(
                f"[ERROR] Failed to load TXT "
                f"{txt_file}: {e}"
            )
    return documents