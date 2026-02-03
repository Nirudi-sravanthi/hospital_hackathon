from langchain_community.llms import Ollama

llm = Ollama(model="llama3")

def symptom_agent(user_input):
    prompt = f"""
    You are a health assistant.
    Give basic advice only.
    Do NOT diagnose diseases.

    User: {user_input}
    """

    return llm.invoke(prompt)
