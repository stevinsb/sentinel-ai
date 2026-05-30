from langchain_ollama import OllamaLLM
llm = OllamaLLM(model="llama3.2")
def analyze_root_cause(incident: dict) -> str:
    prompt = f"""
You are an expert DevOps engineer analyzing a server incident.
Be concise — maximum 4 sentences.

CURRENT METRICS:
- CPU Usage: {incident['cpu']}%
- RAM Usage: {incident['ram']}%
- Disk Usage: {incident['disk']}%

TASK:
1. What is the most likely root cause?
2. How confident are you? (Low/Medium/High)

Answer in plain English, no bullet points.
"""
    try:
        response = llm.invoke(prompt)
        return response.strip()
    except Exception as e:
        return f"AI analysis unavailable: {str(e)}"