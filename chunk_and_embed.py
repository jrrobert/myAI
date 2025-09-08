import os
import json
from langchain.text_splitter import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb

def chunk_and_embed(docs_folder, embedding_model_name="all-MiniLM-L6-v2", chunk_size=500, chunk_overlap=50):
    # Find all .json files in docs_folder
    json_files = [f for f in os.listdir(docs_folder) if f.endswith('.json')]
    if not json_files:
        print("No extracted .json files found in Docs. Run extraction first.")
        return

    # Load embedding model
    print("Loading embedding model...")
    model = SentenceTransformer(embedding_model_name)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)

    # Set up ChromaDB
    client = chromadb.Client()
    collection = client.get_or_create_collection("resume_chunks")

    for json_file in json_files:
        with open(os.path.join(docs_folder, json_file), 'r') as f:
            data = json.load(f)
            text = data['text']
            chunks = text_splitter.split_text(text)
            print(f"Chunked {json_file} into {len(chunks)} pieces.")
            embeddings = model.encode(chunks).tolist()
            ids = [f"{json_file}_chunk_{i}" for i in range(len(chunks))]
            collection.add(
                documents=chunks,
                embeddings=embeddings,
                metadatas=[{"source": json_file, "chunk": i} for i in range(len(chunks))],
                ids=ids
            )
    print("Chunking and embedding complete. Data stored in ChromaDB in-memory instance.")

if __name__ == "__main__":
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Docs')
    chunk_and_embed(folder)
