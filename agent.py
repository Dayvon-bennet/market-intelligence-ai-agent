import time
import random
from datetime import datetime

class MarketIntelligenceAgent:
    def __init__(self, agent_name="AlphaCore-V1"):
        self.name = agent_name
        self.system_active = True
        
    def fetch_live_market_stream(self):
        """Simulates ingestion of a high-velocity data stream."""
        metrics = ["VOLUMETRIC_PRESSURE", "LIQUIDITY_DEPTH", "TRANSACTION_VELOCITY", "ARBITRAGE_GAP"]
        selected_metric = random.choice(metrics)
        base_value = random.uniform(10.0, 500.0)
        
        # Inject deliberate anomalous spikes to test defensive logic
        if random.random() > 0.85:
            base_value *= random.uniform(2.5, 5.0)
            
        return {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "metric": selected_metric,
            "value": round(base_value, 4)
        }

    def execute_anomaly_detection(self, data_point, upper_threshold=650.0):
        """Deductive decision engine to flags operational risks."""
        is_anomaly = data_point["value"] > upper_threshold
        status = "CRITICAL_SPIKE_DETECTED" if is_anomaly else "STABLE"
        return {
            "data": data_point,
            "status": status,
            "action_required": is_anomaly
        }

    def generate_automated_report(self, log_history):
        """Compiles clean business intelligence logs."""
        print(f"\n================ [ {self.name} SUMMARY REPORT ] ================")
        print(f"Report Generated: {datetime.now()}")
        print(f"Total Cycles Evaluated: {len(log_history)}")
        print("-" * 60)
        
        anomalies = [log for log in log_history if log["action_required"]]
        print(f"Total Anomalous Incidents Logged: {len(anomalies)}")
        for idx, item in enumerate(anomalies):
            print(f"  Incident #{idx+1}: [{item['data']['timestamp']}] {item['data']['metric']} jumped to {item['data']['value']}")
        print("=================================================================\n")

if __name__ == "__main__":
    # Initialize the automated system agent
    agent = MarketIntelligenceAgent()
    log_vault = []
    
    print(f"Initializing {agent.name} Autonomous Stream Processor...")
    print("Monitoring inbound data channels for anomalies (Running 5 simulation cycles)...")
    print("-" * 60)
    
    for cycle in range(5):
        raw_stream = agent.fetch_live_market_stream()
        processed_alert = agent.execute_anomaly_detection(raw_stream)
        log_vault.append(processed_alert)
        
        print(f"Cycle {cycle+1} | [{raw_stream['timestamp']}] Logged: {raw_stream['metric']} = {raw_stream['value']} | Status: {processed_alert['status']}")
        time.sleep(0.5)  # Throttles streaming latency
        
    # Compile execution data
    agent.generate_automated_report(log_vault)
      
