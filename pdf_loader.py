from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

def load_policy_chunks():

    all_chunks=[]

    splitter=RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    folder="policy_docs"

    for file in os.listdir(folder):

        if file.endswith(".pdf"):

            path=os.path.join(
                folder,
                file
            )

            reader=PdfReader(path)

            text=""

            for page in reader.pages:

                page_text=page.extract_text()

                if page_text:
                    text += page_text

            chunks=splitter.split_text(text)

            all_chunks.extend(chunks)

    return all_chunks