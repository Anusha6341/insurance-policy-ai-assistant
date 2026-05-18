from sentence_transformers import SentenceTransformer
from FAQ import FAQS
import faiss
import numpy as np
from pdf_loader import load_policy_chunks

model = SentenceTransformer(
    'all-MiniLM-L6-v2'
)

documents = load_policy_chunks()

embeddings=model.encode(documents)

dimension=embeddings.shape[1]

index=faiss.IndexFlatL2(dimension)

index.add(
    np.array(
        embeddings
    ).astype("float32")
)


def retrieve_context(question,k=3):

    query_embedding=model.encode([question])

    distances,indices=index.search(
        np.array(query_embedding).astype("float32"),
        k
    )

    results=[]

    for idx in indices[0]:

        results.append(
            documents[idx]
        )
    return "\n".join(results)
