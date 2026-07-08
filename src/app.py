from src.vectorstore import FaissVectorStore
from src.search import RAGSearch


def chat(user_input, rag_search):
    return rag_search.search_and_summarize(user_input, top_k=3)


if __name__ == "__main__":

    store = FaissVectorStore("faiss_store")
    store.load()

    rag_search = RAGSearch()

    print("Chatbot ready. Type 'exit' to stop.")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        