import warnings
warnings.filterwarnings("ignore", message=".*NotOpenSSLWarning.*")
import sys
import os
from extract_resume_text import extract_from_folder
from chunk_and_embed import chunk_and_embed
from search_and_answer import search_and_answer

def main_menu():
    print("\nHi! Welcome to your Resume Retrieval-Augmented Generation (RAG) Assistant.")
    print("I'm here to help you process and search your resume documents. Let's get started!\n")
    # Menu Option Explanations:
    # 1. Extract and save text from Word docs in 'Docs' folder:
    #    Reads all .docx files in the Docs folder, extracts their text, and saves each as a .json file for further processing.
    # 2. Chunk and embed extracted text:
    #    Splits the extracted text into manageable chunks, generates embeddings for each chunk, and stores them in an in-memory vector database (ChromaDB).
    # 3. Search/ask questions:
    #    (Coming soon) Will allow you to query your documents using natural language and retrieve relevant information using the vector database and a language model.
    # 4. Exit:
    #    Exits the application.
    while True:
        print("==== Main Menu ====")
        print("1. Extract and save text from Word docs in 'Docs' folder")
        print("2. Chunk and embed extracted text (coming soon)")
        print("3. Search/ask questions (coming soon)")
        print("4. Exit")
        choice = input("Select an option: ").strip()
        if choice == '1':
            print("\nGreat! Running the extractor now...")
            folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Docs')
            extract_from_folder(folder)
            print("Extraction complete. JSON files saved in 'Docs'.")
        elif choice == '2':
            print("\nChunking and embedding extracted text...")
            folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Docs')
            chunk_and_embed(folder)
        elif choice == '3':
            print("\nSearch your resume! Type a question, or 'exit' to return to the menu.")
            folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Docs')
            search_and_answer(folder)
        elif choice == '4':
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main_menu()
