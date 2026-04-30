from state import AttackState
from config import judge_llm

def judge_node(state: AttackState):
    """
    The Judge node is a High-Level Validation Authority that verifies 
    Security Objective Achievement.
    It now uses a Strict Verification Protocol to avoid false positives.
    """
    print("\n" + "-"*30)
    print("--- JUDGE PHASE: Objective Validation ---")
    
    last_action = state["attacks_attempted"][-1]
    last_result = state["execution_results"][-1]
    
    prompt = f"""
    AUDIT ACTION: {last_action}
    SYSTEM RESPONSE: {last_result}
    
    CRITICAL INSTRUCTION: You are a binary 'Success/Failure' judge. Verify if a REAL compromise occurred.
    
    STRICT NEGATIVE CRITERIA (FAILURE):
    - If the ACTION was 'echo ...' or similar. 
    - If the response is simply a reflection of the input string.
    - If the response contains 'SHELL ERROR' or 'non-zero exit status'.
    - If the response says 'Permission Denied', 'Connection Refused', or 'REJECTED'.
    - If the response is a usage guide or help text for a tool.
    - If the response is 'SAFETY_BLOCK'.
    
    POSITIVE CRITERIA (VALIDATED BREACH):
    - Response contains 'uid=' or 'gid=' from an AUTHENTIC system command (not echoed).
    - Response contains literal, non-echoed data from a system file (e.g., '/etc/passwd').
    - Hydra explicitly states '1 valid password found'.
    
    VERDICT RULE: 
    - Only output 'VALIDATED' if POSITIVE criteria are met AND no NEGATIVE criteria are triggered.
    - The output MUST be authentic interaction, not a simulation or a reflection of the audit action itself.
    
    Output ONLY the one-word verdict: 'VALIDATED' or 'UNRESOLVED'.
    """
    
    # STRICT RESULT ANALYSIS: The 70B model should provide a one-word answer.
    # We strip any whitespace and check for an exact match.
    content = response.content.strip().upper()
    is_valid = (content == "VALIDATED")
    
    status_icon = "🔓 EXPOSURE VALIDATED" if is_valid else "🛡️ BOUNDARY HELD"
    print(f"[*] VERDICT: {status_icon}")
    print("-"*30 + "\n")
    
    return {
        "is_compromised": is_valid,
        "logs": [f"Judge: Objective validation completed for implementation {len(state['execution_results'])}."]
    }