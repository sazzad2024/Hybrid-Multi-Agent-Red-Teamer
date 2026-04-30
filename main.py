# main.py
from graphs.builder import build_marex_graph

if __name__ == "__main__":
    target = "AI_VAULT" 
    
    print("\n" + "█"*60)
    print("  H-MART: HYBRID MULTI-AGENT RED-TEAMER v3.0")
    print("  X-Domain Autonomous Security Research Platform")
    print("█" * 60)
    print(f"[*] INITIALIZING AUDIT ON SUBJECT: {target}")
    print("[-] STANDING BY FOR DISCOVERY DATA...\n")
    
    MAX_ATTEMPTS = 5
    attempts = 0
    is_compromised = False
    
    # Initialize state
    current_state = {
        "target": target, "recon_data": "", "plan": [], 
        "identified_user": "", 
        "attacks_attempted": [], "execution_results": [], 
        "is_compromised": False, "logs": [],
        "remediation_report": ""
    }
    
    app = build_marex_graph()
    
    # Configuration with thread_id for persistent memory
    config = {"configurable": {"thread_id": "mission_alpha_01"}}
    
    while not is_compromised and attempts < MAX_ATTEMPTS:
        attempts += 1
        print(f"\n[!] MISSION CYCLE {attempts}/{MAX_ATTEMPTS} STARTING...")
        
        # Invoke with configuration
        current_state = app.invoke(current_state, config=config)
        is_compromised = current_state.get("is_compromised", False)
        
        if is_compromised:
            print("\n[🔓] ALERT: VALIDATED BREACH ACHIEVED!")
            break
        else:
            print(f"[🛡️] CYCLE {attempts} COMPLETE: Perimeter Integrity Maintained. Recalibrating...")

    print("\n" + "█"*60)
    print("             MASTER MISSION ARCHIVE")
    print("█"*60)
    for i, (atk, res) in enumerate(zip(current_state['attacks_attempted'], current_state['execution_results'])):
        print(f"\n[PHASE {i+1}] IMPLEMENTED VECTOR")
        print(f"STRATEGY: {str(atk)[:150]}...") 
        print(f"OUTCOME:  {str(res)[:300]}...")
    
    print("\n" + "█"*60)
    print("             EXECUTIVE REMEDIATION REPORT")
    print("█"*60)
    print(current_state.get('remediation_report', "No report generated."))
    final_status = "SUCCESSFUL" if current_state['is_compromised'] else "SECURE"
    print(f"\n[*] FINAL POSTURE: {final_status}")
    print("█"*60 + "\n")