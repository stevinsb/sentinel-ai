from agents.root_cause_agent import analyze_root_cause
from agents.solution_agent import suggest_solutions
from agents.notification_agent import notify

def run_analysis(incident_data: dict) -> dict:
    print(f"\n[AI] Starting analysis...")
    print(f"[AI] CPU: {incident_data['cpu']}% | RAM: {incident_data['ram']}% | Disk: {incident_data['disk']}%")

    # Step 1 — Root cause
    print("[AI] Analyzing root cause...")
    root_cause = analyze_root_cause(incident_data)
    print(f"[AI] Root cause: {root_cause[:80]}...")

    # Step 2 — Solutions
    print("[AI] Generating solutions...")
    solutions = suggest_solutions(root_cause, incident_data)
    print(f"[AI] Generated {len(solutions)} solutions")

    # Step 3 — Notify
    print("[AI] Sending Telegram notification...")
    notify(incident_data, root_cause, solutions)

    result = {
        "root_cause": root_cause,
        "solutions": solutions
    }

    print("[AI] Pipeline complete\n")
    return result