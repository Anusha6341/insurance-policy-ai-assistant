from sentence_transformers import SentenceTransformer
from FAQ import FAQS
import faiss
import numpy as np

model = SentenceTransformer(
    'all-MiniLM-L6-v2'
)

documents = [
    faq["answer"]
    for faq in FAQS
]

embeddings=model.encode(documents)

dimension=embeddings.shape[1]

index=faiss.IndexFlatL2(dimension)

index.add(
    np.array(
        embeddings
    ).astype("float32")
)


def retrieve_context(question,k=1):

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