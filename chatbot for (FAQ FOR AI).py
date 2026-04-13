
def ai_faq_chatbot():
    print("🤖 AI FAQ Chatbot (type 'exit' to quit)\n")

    faqs = {
        "what is ai": "AI (Artificial Intelligence) is the simulation of human intelligence in machines.",
        "what is machine learning": "Machine Learning is a subset of AI that allows systems to learn from data.",
        "what is deep learning": "Deep Learning is a type of machine learning using neural networks with many layers.",
        "what is nlp": "NLP (Natural Language Processing) helps computers understand human language.",
        "what is computer vision": "Computer Vision enables machines to interpret and process visual data.",
        "applications of ai": "AI is used in healthcare, finance, robotics, self-driving cars, and more.",
        "is ai dangerous": "AI can be risky if misused, but it is generally safe when developed responsibly.",
        "difference between ai and ml": "AI is a broad field; ML is a subset that focuses on learning from data.",
        "future of ai": "AI will continue to grow and impact jobs, industries, and daily life."
    }

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["exit", "quit", "bye"]:
            print("Chatbot: Goodbye! 👋")
            break

        found = False

        for question, answer in faqs.items():
            if question in user_input:
                print("Chatbot:", answer)
                found = True
                break

        if not found:
            print("Chatbot: Sorry, I don't understand. Please ask AI-related questions.")

if __name__ == "__main__":
    ai_faq_chatbot()