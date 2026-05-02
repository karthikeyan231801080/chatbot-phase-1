def run_chatbot():
    print("Welcome to the Career Guidance Chatbot! (Type 'exit' to quit)\n")
    while True:
        user_input = input("You: ").strip().lower()
        
        if user_input in ['exit', 'quit']:
            print("Chatbot: Goodbye! Best of luck with your career.")
            break
            
        if "data science" in user_input:
            print("Chatbot: Career path for Data Science: Learn Mathematics & Statistics -> Master Python/R & SQL -> Learn Machine Learning -> Build Projects -> Apply for Junior Data Scientist roles.")
        elif "software developer" in user_input:
            print("Chatbot: Required skills for a Software Developer: Strong understanding of Data Structures and Algorithms, proficiency in languages like Python/Java/C++, version control (Git), and problem-solving skills.")
        elif "interview" in user_input:
            print("Chatbot: Interview Tips: Research the company thoroughly, practice coding and system design, use the STAR method for behavioral questions, and prepare insightful questions to ask your interviewer.")
        elif "web development" in user_input:
            print("Chatbot: Career path for Web Development: Learn HTML/CSS/JavaScript -> Learn a frontend framework (React/Vue) -> Learn backend (Node.js/Python) -> Build full-stack projects -> Apply for Web Developer roles.")
        elif "ai" in user_input or "artificial intelligence" in user_input:
            print("Chatbot: Career path for AI: Strong math foundations -> Master Python -> Learn Machine Learning & Deep Learning frameworks -> Study NLP or Computer Vision -> Apply for AI Engineer roles.")
        elif "cybersecurity" in user_input:
            print("Chatbot: Career path for Cybersecurity: Understand networking and OS -> Learn security fundamentals -> Get certifications (CompTIA Security+, CEH) -> Practice on TryHackMe/HackTheBox -> Apply for Security Analyst roles.")
        else:
            print("Chatbot: Please ask about careers like data science, web development, AI, or cybersecurity.")

if __name__ == "__main__":
    run_chatbot()
