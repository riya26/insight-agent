import joblib
import os
from agent.rag_agent import answer_general_query

def classify_input(user_input):
    try:
        features = list(map(float, user_input.strip().split()))
        model = joblib.load("model/random_forest_model.pkl")
        prediction = model.predict([features])
        return f"Prediction: {prediction[0]}"
    except:
        return answer_general_query(user_input)

if __name__ == "__main__":
    while True:
        query = input("Ask a question or enter features (e.g., 4 5): ")
        if query.lower() in ["exit", "quit"]:
            break
        result = classify_input(query)
        print(result)
