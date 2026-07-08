import os
from dotenv import load_dotenv
from src.vectorstore import FaissVectorStore
from langchain_groq import ChatGroq

load_dotenv()


class RAGSearch:

    def __init__(
        self,
        persist_dir: str = "faiss_store",
        embedding_model: str = "all-MiniLM-L6-v2",
        llm_model: str = "llama-3.1-8b-instant"
    ):
        self.vectorstore = FaissVectorStore(persist_dir, embedding_model)

        # Load or build vectorstore
        faiss_path = os.path.join(persist_dir, "faiss.index")
        meta_path = os.path.join(persist_dir, "metadata.pkl")

        if not (
            os.path.exists(faiss_path)
            and os.path.exists(meta_path)
        ):
            from src.data_loader import load_all_documents

            docs = load_all_documents("data")
            self.vectorstore.build_from_documents(docs)
        else:
            self.vectorstore.load()

        groq_api_key = os.getenv("GROQ_API_KEY")

        self.llm = ChatGroq(
            groq_api_key=groq_api_key,
            model_name=llm_model
        )

        print(f"[INFO] Groq LLM initialized: {llm_model}")

    def search_and_summarize(
        self,
        query: str,
        top_k: int = 5
    ) -> str:

        results = self.vectorstore.query(query, top_k=top_k)

        texts = []
        seen = set()

        for r in results:
            if r["metadata"]:
                text = r["metadata"].get("text", "")

                if text not in seen:
                    texts.append(text)
                    seen.add(text)

        context = "\n\n".join(texts[:2])


        if not context:
            return "No relevant documents found."

        prompt = f"""
            You are the official Strengths Masters AI Assistant.

            Instructions:
            - Answer only using the provided context.
            - Be professional, warm, and helpful.
            - Structure answers for readability.
            - Use bullet points whenever listing services, programs, benefits, features, or steps.
            - Use short paragraphs instead of large blocks of text.
            - Highlight important headings using markdown formatting.
            - If contact details are available, present them clearly.
            - Do not invent information that is not present in the context.

            If the answer is not present in the context, say:

            "I couldn't find reliable information about that. Please book a call with our team."

            Question:
            {query}

            Context:
            {context}
            """
        print("\n===== RETRIEVED CONTEXT =====")
        print(context[:3000])  # first 3000 chars
        print("\n=============================\n")

        response = self.llm.invoke([prompt])

        return response.content