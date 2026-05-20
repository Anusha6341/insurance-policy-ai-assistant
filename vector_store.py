import pickle
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

model=SentenceTransformer(
    "all-MiniLM-L6-v2"
)

index=faiss.read_index(
    "faiss_index/index.faiss"
)

with open(
    "faiss_index/metadata.pkl",
    "rb"
) as f:

    docs=pickle.load(f)


def retrieve_context(
        question,
        k=3,
        threshold=50
):
    
    embedding=model.encode(
        [question], 
        normalize_embeddings=True
    )

    distances,indices=(
        index.search(
            np.array(
                embedding
            ).astype(
                "float32"
            ),
            k
        )
    )

    results=[]
    
    for score,idx in zip(
            distances[0],
            indices[0]
    ):

        if score < threshold:
          
            results.append({

                "content":
                docs[idx]["content"],

                "source":
                docs[idx]["source"]

            })


    return results