
# Day 11 - AI Agent Exploration

def understand_project():
    print("College FAQ Helper - Project Analysis")
    print("--------------------------------------")

    files = {
        "hello.py": "Basic Python program",
        "basics.py": "Python fundamentals",
        "rules_bot.py": "Rule-based chatbot",
        "faq_reader.py": "Reads FAQ data",
        "ml_fruit.py": "Fruit prediction using ML",
        "ml_groups.py": "Student grouping using ML",
        "app.py": "Flask web application",
        "ask_gemini.py": "Connects Python with Gemini API"
    }

    for filename, purpose in files.items():
        print(filename, ":", purpose)

    print("\nProject Workflow:")
    print("1. User enters a question")
    print("2. Flask receives the question")
    print("3. FAQ system processes the question")
    print("4. Answer is displayed to the user")

    print("\nProject analysis completed!")


understand_project()
