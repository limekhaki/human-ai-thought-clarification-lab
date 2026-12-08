import os
import re
from typing import List

import lancedb
import ollama
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="WGsA Meaning Lab Local RAG Bridge")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = os.getenv("LANCEDB_PATH", "./data/lancedb")
TABLE_NAME = os.getenv("LANCEDB_TABLE", "books")
EMBED_MODEL = os.getenv("OLLAMA_EMBED_MODEL", "bge-m3")


class SearchQuery(BaseModel):
    query: str
    top_k: int = 2


def split_sentences(text: str) -> List[str]:
    parts = re.split(r"([。！？\?!])", text)
    sentences = []
    for i in range(0, len(parts) - 1, 2):
        sentence = (parts[i] + parts[i + 1]).strip()
        if len(sentence) > 8:
            sentences.append(sentence)
    if len(parts) % 2 == 1 and parts[-1].strip():
        sentences.append(parts[-1].strip())
    return sentences


@app.post("/api/search")
async def search_knowledge(req: SearchQuery):
    try:
        db = lancedb.connect(DB_PATH)
        table = db.open_table(TABLE_NAME)

        embed_resp = ollama.embeddings(
            model=EMBED_MODEL,
            prompt=req.query,
            options={"keep_alive": "10s"},
        )
        query_vector = embed_resp["embedding"]

        search_results = table.search(query_vector).limit(req.top_k).to_pandas()

        extracted_sentences = []
        for _, row in search_results.iterrows():
            text = row.get("text", "")
            title = row.get("title", "Unknown Source")
            for sent in split_sentences(text)[:2]:
                extracted_sentences.append({"source": title, "sentence": sent})
                if len(extracted_sentences) >= req.top_k:
                    break
            if len(extracted_sentences) >= req.top_k:
                break

        return {"results": extracted_sentences}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
