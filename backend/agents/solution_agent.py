from langchain_ollama import OllamaLLM
llm = OllamaLLM(model="llama3.2")

def suggest_solutions(root_cause: str, incident: dict) -> list:
    prompt = f"""
You are a senior DevOps engineer. Give exactly 3 fix suggestions.

ROOT CAUSE: {root_cause}

METRICS: CPU {incident['cpu']}% | RAM {incident['ram']}% | Disk {incident['disk']}%

Format your response EXACTLY like this, nothing else:
FIX1: [one sentence action]
FIX2: [one sentence action]  
FIX3: [one sentence action]
"""
    try:
        response = llm.invoke(prompt)
        solutions = []
        for line in response.strip().split("\n"):
            line = line.strip()
            if line.startswith("FIX1:"):
                solutions.append({"rank": 1, "action": line[5:].strip()})
            elif line.startswith("FIX2:"):
                solutions.append({"rank": 2, "action": line[5:].strip()})
            elif line.startswith("FIX3:"):
                solutions.append({"rank": 3, "action": line[5:].strip()})
        if not solutions:
            solutions = [{"rank": 1, "action": response.strip()}]
        return solutions
    except Exception as e:
        return [{"rank": 1, "action": f"Manual investigation required: {str(e)}"}]