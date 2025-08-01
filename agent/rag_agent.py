def answer_general_query(query):
    responses = {
        "what is ai": "AI stands for Artificial Intelligence.",
        "what is ml": "ML stands for Machine Learning.",
    }
    return responses.get(query.lower(), "Sorry, I don't understand the question.")
