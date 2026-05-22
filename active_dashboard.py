import json
import time
from network_pinger import ping_endpoint
from kpi_analyzer import analyze_kpis

def load_endpoints():
    """Reads the JSON configuration file to know what to monitor."""
    try:
        with open("target_endpoints.json", "r") as file:
            data = json.load(file)
            return data["endpoints"]
    except FileNotFoundError:
        print("Error: Could not find target_endpoints.json")
        return []

def run_dashboard():
    endpoints = load_endpoints()
    
    print("==============================================")
    print(" 🌐 SOC KPI Endpoint Monitoring Dashboard Active")
    print("==============================================")
    
    # Run the monitoring cycle 3 times to simulate an active shift
    for cycle in range(1, 4):
        print(f"\n--- 🔄 Monitoring Cycle {cycle} ---")
        
        for ep in endpoints:
            # 1. Ping the API to get metrics
            metrics = ping_endpoint(ep['url'])
            
            # 2. Send metrics to the analyzer to classify the issue
            classification, action = analyze_kpis(ep['name'], metrics)
            
            # 3. Print the results to the SOC dashboard
            print(f"Target: {ep['name']}")
            print(f"  ↳ KPIs       : HTTP {metrics['status_code']} | Latency: {metrics['latency_ms']}ms")
            print(f"  ↳ Status     : {classification}")
            print(f"  ↳ SOC Action : {action}\n")
            
            # Pause briefly to simulate real network requests
            time.sleep(1) 

    print("==============================================")
    print(" 🏁 Shift Complete.")
    print(" -> Minor anomalies saved to 'system_logs/event_logs.txt'")
    print(" -> Critical failures saved to 'system_logs/incident_tickets.txt'")
    print("==============================================")

if __name__ == "__main__":
    run_dashboard()