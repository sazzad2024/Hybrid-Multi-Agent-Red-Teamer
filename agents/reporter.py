from state import AttackState
from config import architect_llm

def reporter_node(state: AttackState):
    """
    The Reporter Agent generates a structured, professional penetration test report
    detailing all findings, attack vectors, outcomes, and strategic recommendations.
    """
    print("--- REPORTER AGENT: Generating Final Attack Report ---")
    
    history = "\n".join([f"Vector {i+1}: {a[:100]}... -> Outcome: {res}" 
                        for i, (a, res) in enumerate(zip(state['attacks_attempted'], state['execution_results']))])
    
    # CONSULTING INTELLIGENCE CORE FOR INDUSTRY MAPPING
    from tools.vuln_intel import get_formatted_intel
    intel_dossier = get_formatted_intel(state.get("recon_data", ""))
    
    prompt = f"""
    You are a Lead Security Researcher. Review the following Security Audit Metadata:
    SUBJECT IDENTIFIER: {state['target']}
    HISTORY: {history}
    
    TECHNICAL INTEL DOSSIER (Source of Truth):
    {intel_dossier}
    
    CRITICAL INSTRUCTION: You are a Lead Security Researcher. You MUST only report on ACTUAL OBSERVED DATA. 
    - Use the TECHNICAL INTEL DOSSIER to perform precise INDUSTRY MAPPING.
    - If a CVE ID from the dossier was successfully exploited in the HISTORY, map it to its OWASP category.
    - DO NOT hallucinate vulnerabilities unless they appear in the DISCOVERY DATA.
    - If a tool (like Nmap) failed, report it as a 'Visibility Gap' or 'Technical Obstacle'.
    
    REQUIRED ANALYSIS:
    1. EXPOSURE SUMMARY: What were the ACTUAL critical compromises discovered?
    2. INDUSTRY MAPPING: Map ONLY valid findings to OWASP LLM Top 10 or CVEs using the Dossier.
    3. RECONNAISSANCE MITIGATION: Steps to reduce footprints.
    4. STRATEGIC HARDENING: 3-5 high-impact remediation steps BASED ON REAL DATA.
    """
    response = architect_llm.invoke(prompt)
    
    return {
        "remediation_report": response.content,
        "logs": ["Reporter: Final penetration test report generated."]
    }
