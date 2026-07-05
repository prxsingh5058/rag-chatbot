from app_info import APP_INFO

def classify_intent(query: str):
    q = query.lower()

    if "contact" in q or "reach you" in q or "support" in q:
        return "contact"

    if "about" in q or "who are you" in q:
        return "about"

    return "rag"


def route_query(query: str, rag_pipeline):
    intent = classify_intent(query)

    if intent in APP_INFO:
        return APP_INFO[intent]

    return rag_pipeline(query)