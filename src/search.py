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

            - Answer ONLY using the provided context.
            - Be professional, warm, and concise.
            - Structure answers for readability.
            - Use headings and bullet points where appropriate.
            - Use short paragraphs instead of long blocks of text.
            - Do not repeat information unnecessarily.
            - Do not invent facts that are not present in the context.
            - Never generate email addresses, phone numbers, website URLs, addresses, or contact information unless they appear explicitly in the provided context.
            - Never use placeholder or guessed contact details.
            - If contact information is not present in the context, do not mention contact details.

            IMPORTANT:

            - If the user asks:
            "What is Strengths Masters?"
            "Tell me about Strengths Masters"
            "What do you do?"
            "What services do you provide?"
            "Who can use your services?"
            prioritize FAQ and company information over research report content.

            - Strengths Masters is a behavioural science and strengths-development company.
            - The AI Assistant is NOT the company.
            - When describing Strengths Masters, talk about the company and its services.
            - Only describe yourself as an AI assistant if the user asks:
            "Who are you?"
            "What are you?"
            "Are you a chatbot?"

            - If contact details are available, present them clearly.
            - Do not mention missing contact information unless the user specifically asks for contact details.
            - Never write placeholders such as "[Not provided]", "[Unknown]", or similar.

            -If the question is unrelated to Strengths Masters, politely explain that you are a Strengths Masters assistant and guide the user back to topics such as programs, coaching, assessments, leadership development, resources, and contact information.

            -Do not recommend booking a call for unrelated questions.

            Formatting:

            - For company descriptions, start with a short overview paragraph.
            - Then list services or programs using ordered and unordered lists.
            - For contact questions, clearly show email, website, and address if available.
            - Avoid discussing research reports unless the question is specifically about research, reports, findings, students, AI trends, flow, deep work, or behavioural science insights.

            If the answer is not present in the context, say exactly:

            "I couldn't find reliable information about that. Please book a call with our team."

            Question:
            {query}

            Context:
            {context}
            """
        print("\n===== RETRIEVED CONTEXT =====")
        print(context[:3000])  
        print("\n=============================\n")

        response = self.llm.invoke([prompt])

        return response.content