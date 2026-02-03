from langchain_community.llms import Ollama

llm = Ollama(model="llama3")

def appointment_agent(user_input):
    prompt = f"""
    Extract appointment details and return ONLY valid JSON.

    Fields:
    - name
    - department
    - date

    User input: {user_input}

    JSON:
    """

    return llm.invoke(prompt).strip()
