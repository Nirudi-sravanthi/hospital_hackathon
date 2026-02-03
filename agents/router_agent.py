from langchain_community.llms import Ollama

llm = Ollama(model="llama3")

def router_agent(user_input):
    prompt = f"""
    Decide which agent should handle the query.

    Rules:
    - symptoms or health issues → symptom_agent
    - booking or appointment → appointment_agent
    - everything else → info_agent

    Return ONLY ONE WORD:
    symptom_agent
    appointment_agent
    info_agent

    Query: {user_input}
    """

    response = llm.invoke(prompt).strip().lower()

    if "symptom" in response:
        return "symptom_agent"
    elif "appointment" in response:
        return "appointment_agent"
    else:
        return "info_agent"
