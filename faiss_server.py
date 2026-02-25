from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

app = FastAPI()

# Modelo de embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")

# Inicializar FAISS
dimension = 384  # dimensión del modelo all-MiniLM-L6-v2
index = faiss.IndexFlatL2(dimension)
documentos = []  # lista para guardar textos originales

class Documento(BaseModel):
    texto: str
    respuesta: str

@app.post("/guardar")
def guardar(doc: Documento):
    embedding = model.encode([doc.texto])
    index.add(np.array(embedding, dtype=np.float32))
    documentos.append({"texto": doc.texto, "respuesta": doc.respuesta})
    return {"mensaje": "Documento guardado", "total": len(documentos)}

@app.get("/buscar")
def buscar(texto: str, k: int = 3):
    embedding = model.encode([texto])
    D, I = index.search(np.array(embedding, dtype=np.float32), k)
    resultados = []
    for idx in I[0]:
        if idx < len(documentos):
            resultados.append(documentos[idx])
    return {"resultados": resultados}