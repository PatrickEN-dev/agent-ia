from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

FOLDER_BASE = "base"


def create_db():
    documents = load_documnents()
    chunks = divide_documents_in_chunks(documents)
    vectorized_chunks = vectorize_chunks_with_embedding(chunks)


def load_documnents():
    loader = PyPDFDirectoryLoader(FOLDER_BASE, glob="*.pdf")
    documents = loader.load()
    return documents


def divide_documents_in_chunks(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000, chunk_overlap=500, length_function=len, add_start_index=True
    )
    chunks = text_splitter.split_documents(documents)
    print(len(chunks))
    return chunks


def vectorize_chunks_with_embedding(chunks):
    pass


create_db()
