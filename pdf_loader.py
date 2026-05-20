from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

def load_documents():

    splitter=RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    docs=[]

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

                extracted=page.extract_text()

                if extracted:
                    text += extracted

            chunks=splitter.split_text(text)

            for i,chunk in enumerate(chunks):

                docs.append({

                    "content":chunk,

                    "source":file,

                    "chunk_id":i
                })

    return docs