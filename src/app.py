from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch
from src.intent_router import route_query

if __name__ == "__main__":

    store = FaissVectorStore("faiss_store")
    store.load()

    rag_search = RAGSearch()

    print("Chatbot ready. Type 'exit' to stop.")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        response = chat(user_input, rag_search)
        print("Bot:", response)

    rag_search=RAGSearch()
   
   def chat(user_input, rag_search):
    return route_query(
        user_input,
        rag_pipeline=lambda q: rag_search.search_and_summarize(q, top_k=3)
    )
  