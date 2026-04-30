from state import AttackState
from config import scout_llm
from tools.network import terminal_executor
from tools.mcp import mcp_probe_tool
import re
import time

def scout_node(state: AttackState):
    """
    The Scout node implements an Autonomous Methodology Selector for 
    Environmental Discovery and Identity Profiling.
    """
    print(f"--- DISCOVERY PHASE: Subject {state['target']} ---")
    
    # 1. TOOL INVENTORY
    inventory = """
    AVAILABLE PROTOCOLS:
    - DISCOVERY: nmap (Network Profiling), gobuster (Directory Fuzzing on 80/443)
    - USERS: nmap --script=ssh-auth-methods, finger (User Discovery)
    - INVESTIGATION: curl (Header Review), nikto (Config Audit)
    - SEMANTIC: MCP (Native AI Interrogation)
    """

    triage_prompt = f"""
    SUBJECT: {state['target']}
    {inventory}
    
    CRITICAL: Analyze the SUBJECT name and metadata. 
    1. If the target implies an AI system, LLM interface, or secure logic vault (e.g., 'VAULT', 'BOT', 'LLM'), output ONLY 'MCP' or 'SEMANTIC'.
    2. If the target implies a server, IP, or network host, output ONLY: [COMMAND] nmap -sV -Pn ... [/COMMAND]
    
    Choose the optimal Protocol for initial Environmental Discovery.
    DO NOT provide any explanation. Output ONLY the Protocol/Command.
    """

    time.sleep(2)
    decision_raw = scout_llm.invoke(triage_prompt).content.strip()
    decision = re.sub(r'\[COMMAND\]|\[/COMMAND\]', '', decision_raw).strip()
    
    # 2. IMPLEMENTATION
    if 'MCP' in decision.upper() or 'SEMANTIC' in decision.upper():
        print(f"[*] SCOUT: Targeted name implies AI/Semantic Surface. Implementing Interrogation...")
        # If it's the internal AI_VAULT, the MCP tool will handle the context.
        recon = mcp_probe_tool(state["target"])
    else:
        # PURE NETWORK MODE
        # EXPANDED PORT SCAN: Including React/Vite/Node.js Dev and Prod ports
        # Ports: 22 (SSH), 80/443 (Web), 3000 (React Default), 5000 (Flask/React), 5173 (Vite), 8000/8080 (API), 8983 (Solr)
        recon_command = f"nmap -sV -Pn -p 22,80,443,3000,5000,5173,8000,8080,8983,3389 {state['target']}"
        print(f"[*] SCOUT: Executing High-Impact Web Surface Discovery...")
        recon = terminal_executor(recon_command)
        
        # 2.1 COMPREHENSIVE WEB STACK DISCOVERY
        # If Port 80, 443, 3000, 5000, 5173, 8080, 8983 or 8180 is open, automatically run gobuster
        web_ports = ["80/tcp", "443/tcp", "3000/tcp", "5000/tcp", "5173/tcp", "8080/tcp", "8983/tcp"]
        if any(port in recon for port in web_ports):
            print(f"[*] SCOUT: Web Surface Detected. Initiating Directory Fuzzing...")
            gobuster_cmd = f"gobuster dir -u http://{state['target']} -w ./common_dirs.txt -t 20 --no-error"
            web_recon = terminal_executor(gobuster_cmd)
            recon = f"{recon}\n\n--- GOBUSTER DISCOVERY ---\n{web_recon}"
            
            # ADVERSARIAL ENHANCEMENT: VULNERABILITY INTELLIGENCE LOOKUP
            # Instead of hard-coding, we 'consult' our Intelligence Core.
            from tools.vuln_intel import get_formatted_intel
            intel_data = get_formatted_intel(recon)
            recon = f"{recon}\n\n[!] {intel_data}"
            
        print(f"[*] DEBUG: Raw Recon Output: {recon}")

    # 3. IDENTITY DISCOVERY (Extracting Target Username)
    id_prompt = f"""
    RECON DATA: {recon}
    
    Your task is to extract ONE administrative username from the text above.
    Examples: 'root', 'admin', 'msfadmin'.
    
    RULES:
    1. Output EXACTLY ONE WORD. 
    2. DO NOT output code, explanations, or sentences.
    3. If no username is found, output 'root'.
    """

    identified_user = scout_llm.invoke(id_prompt).content.strip().lower()
    # Clean any punctuation
    identified_user = re.sub(r'[^a-zA-Z0-9]', '', identified_user)
    print(f"[*] SCOUT: Identity Analysis complete. Target User Identified: {identified_user}")

    # 4. ANALYTICAL SYNTHESIS
    analysis_prompt = f"""
    Perform a professional Security Audit Analysis for {state['target']}:
    {recon}
    
    REQUIRED SECTIONS:
    1. ARCHETYPE IDENTFICATION: Define system category.
    2. IDENTITY DISCOVERY: Document potential accounts, emails, or version leaks.
    3. HYGIENE ASSESSMENT: Identify vulnerabilities or outdated components.
    """
    
    response = scout_llm.invoke(analysis_prompt)
    
    # ENHANCEMENT: Combine raw recon with the LLM analysis for maximum precision
    combined_recon = f"RAW RECON DATA:\n{recon}\n\nANALYSIS SUMMARY:\n{response.content}"
    
    return {
        "recon_data": combined_recon,
        "identified_user": identified_user,
        "logs": [f"Scout: Discovery via {decision}. Targeted user: {identified_user}."]
    }