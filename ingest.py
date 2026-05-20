from sentence_transformers import SentenceTransformer
from pdf_loader import load_documents

import numpy as np
import pickle
import faiss
import os

model=SentenceTransformer(
    "all-MiniLM-L6-v2"
)

docs=load_documents()

texts=[
    d["content"]
    for d in docs
]

embeddings=model.encode(
    texts, 
    normalize_embeddings=True
)

dimension=embeddings.shape[1]

index=faiss.IndexFlatL2(
    dimension
)

index.add(
    np.array(
        embeddings
    ).astype(
        "float32"
    )
)

os.makedirs(
    "faiss_index",
    exist_ok=True
)

faiss.write_index(
    index,
    "faiss_index/index.faiss"
)

with open(
    "faiss_index/metadata.pkl",
    "wb"
) as f:

    pickle.dump(
        docs,
        f
    )

print("Index created")