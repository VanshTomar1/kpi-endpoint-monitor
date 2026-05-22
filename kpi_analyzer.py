import os
from datetime import datetime

def analyze_kpis(name, metrics):
    """
    The Core SOC Logic: Differentiates between normal behavior, 
    minor Events, and critical Incidents based on strict KPI thresholds.
    """
    code = metrics['status_code']
    latency = metrics['latency_ms']
    url = metrics['url']
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Ensure the logs folder exists
    os.makedirs("system_logs", exist_ok=True)

    classification = "NORMAL"
    action = "None"

    # --- RULE 1: INCIDENT (Critical Service Failure) ---
    # If the server is down (500+) OR it takes longer than 3 seconds to load (Timeout)
    if code >= 500 or latency >= 3000:
        classification = "🚨 INCIDENT"
        action = "Escalate to L2 / Initiate Bridge Call"
        
        # Automatically generate a ticket
        with open("system_logs/incident_tickets.txt", "a") as f:
            f.write(f"[{timestamp}] TICKET-AUTO-GEN: {name} ({url})\n")
            f.write(f"   -> FAILURE: Status {code}, Latency {latency}ms\n\n")

    # --- RULE 2: EVENT (Anomaly or Minor Issue) ---
    # If the page loads but it's very slow (800ms+) OR it's a simple broken link (404)
    elif code == 404 or latency >= 800:
        classification = "⚠️ EVENT"
        action = "Log and Monitor closely"
        
        # Log it so developers can fix the slow page later
        with open("system_logs/event_logs.txt", "a") as f:
            f.write(f"[{timestamp}] EVENT: {name} - Code: {code}, Latency: {latency}ms\n")

    # --- RULE 3: NORMAL ---
    else:
        classification = "✅ NORMAL"
        action = "No action required"

    return classification, action