from crewai.tools import tool

@tool("Ask Interview Question")
def ask_interview_question(question: str) -> str:
    """
    Asks the candidate a single interview question in the terminal and waits for their answer.
    Use this tool to ask one question at a time. Do not combine multiple questions.
    """
    print(f"\n\033[1;36m[Interviewer]\033[0m: {question}")
    answer = input("\033[1;32m[Your Answer]\033[0m: ")
    return answer
