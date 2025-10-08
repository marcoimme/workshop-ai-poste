from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
import faiss
import numpy as np
# Nome della cartella dove hai salvato il db
db_path = "pdf_db"

# Stesso modello di embeddings usato per la creazione
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2")

# Carica il DB salvato
db = FAISS.load_local(db_path, embeddings,
                      allow_dangerous_deserialization=True)

# Recupera tutti i documenti
print("=== Documenti salvati in FAISS ===")
all_docs = db.similarity_search(" ", k=db.index.ntotal)  # recupera tutto

for i, doc in enumerate(all_docs, 1):
    print(f"\n--- Documento {i} ---")
    print("Testo:", doc.page_content[:300], "...")
    print("Metadata:", doc.metadata)

print("\nTotale chunk indicizzati:", len(all_docs))
# Ispeziona i vettori salvati
print("\n=== Vettori salvati in FAISS ===")

for i in range(db.index.ntotal):
    doc_id = db.index_to_docstore_id[i]
    doc = db.docstore.search(doc_id)
    print(f"Doc {i}:", doc.page_content[:60])
    print("Embedding:", db.index.reconstruct(i)[:20], "...\n")
