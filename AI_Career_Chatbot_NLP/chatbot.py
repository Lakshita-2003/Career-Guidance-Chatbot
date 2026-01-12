import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt')

print("🤖 AI Career Chatbot (NLP Based)")
print("Type 'exit' to quit\n")

def predict_career(user_input):
    tokens = word_tokenize(user_input.lower())

    if any(word in tokens for word in ["code", "coding", "computer", "software", "programming"]):
        return "Suggested Career: Software Engineer / Data Scientist"

    elif any(word in tokens for word in ["biology", "medical", "doctor", "medicine"]):
        return "Suggested Career: Doctor / Biotechnologist"

    elif any(word in tokens for word in ["business", "management", "marketing"]):
        return "Suggested Career: Business Analyst / Manager"

    elif any(word in tokens for word in ["design", "art", "creative"]):
        return "Suggested Career: Designer / Animator"

    else:
        return "Sorry, I couldn't understand. Please describe your interest clearly."

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Bot: Goodbye! Best of luck 😊")
        break
    print("Bot:", predict_career(user_input))
