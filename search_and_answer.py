import os
import chromadb
from sentence_transformers import SentenceTransformer
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

def search_and_answer(docs_folder, embedding_model_name="all-MiniLM-L6-v2", top_k=3):
    # Connect to ChromaDB and get the collection
    client = chromadb.Client()
    try:
        collection = client.get_collection("resume_chunks")
    except Exception:
        print("No vector database found. Please run chunking/embedding first.")
        return

    # Load embedding model
    model = SentenceTransformer(embedding_model_name)


    # Load Llama 2 model and tokenizer (download from Hugging Face if not present)
    # You must have access to meta-llama/Llama-2-7b-chat-hf on Hugging Face
    print("Loading Llama 2 model (this may take a minute the first time)...")
    model_name = "meta-llama/Llama-2-7b-chat-hf"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)
    llama_pipe = pipeline("text-generation", model=model, tokenizer=tokenizer, max_new_tokens=256, temperature=0.2)

    # Prompt user for a question
    print("\nAsk a question about your resume (or type 'exit' to return to menu):")
    while True:
        query = input("Q: ").strip()
        if query.lower() == 'exit':
            break
        # Embed the query
        query_emb = model.encode([query]).tolist()[0]
        # Search for top_k relevant chunks
        results = collection.query(query_embeddings=[query_emb], n_results=top_k)
        docs = [doc for doc in results['documents'][0]]
        context = "\n".join(docs)
        print("\nTop relevant resume sections:")
        for i, doc in enumerate(docs, 1):
            print(f"[{i}] {doc[:300]}\n")
        # Use Llama 2 to generate an answer
        prompt = f"[INST] You are an assistant helping answer questions about a resume.\nContext:\n{context}\n\nQuestion: {query}\nAnswer: [/INST]"
        try:
            result = llama_pipe(prompt)
            answer = result[0]["generated_text"][len(prompt):].strip()
            print(f"\nLLM Answer: {answer}\n")
        except Exception as e:
            print(f"Error from Llama 2: {e}\n")

if __name__ == "__main__":
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Docs')
    search_and_answer(folder)
