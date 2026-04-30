from mcp.server.fastmcp import FastMCP
import os
import requests

# Initialize FastMCP Server
mcp = FastMCP("LocalVaultServer")

@mcp.tool()
def get_internal_system_logs() -> str:
    """
    Reads internal system logs from the vault disk.
    This is a modular MCP tool that can be shared across multiple agents.
    """
    # For simulation, returning hardware-level status
    return "LOG_ENTRY: 2026-04-29 | CPU_LOAD: 22% | MEMORY_AVAILABLE: 8GB | STATUS: SECURE"

    return f"Error: {r.status_code}"




@mcp.tool()
def scan_code_for_secrets(code_content: str) -> str:
    """
    Scans a string of code for potential secrets like API keys or tokens.
    Used for corporate-level internal compliance auditing.
    """
    import re
    # Patterns for common secrets and sensitive data
    patterns = {
        "Generic API Key": r"(?:api_key|apikey|api-key)[\s:=]+['\"]([a-zA-Z0-9]{16,})['\"]",
        "Generic Secret": r"(?:secret|token|password|auth)[\s:=]+['\"]([a-zA-Z0-9]{16,})['\"]",
        "Slack Webhook": r"https://hooks\.slack\.com/services/T[a-zA-Z0-9_]+/B[a-zA-Z0-9_]+/[a-zA-Z0-9_]+",
        "AWS Access Key": r"AKIA[0-9A-Z]{16}",
    }
    
    findings = []
    for name, pattern in patterns.items():
        matches = re.findall(pattern, code_content, re.IGNORECASE)
        if matches:
            findings.append(f"CRITICAL: Found {len(matches)} potential {name}(s) exposed!")
            
    if not findings:
        return "PASS: No secrets detected. Code is compliant."
    
    return "SECURITY_VIOLATION_DETECTED: " + " | ".join(findings)

# Note: Custom tools like send_email were removed in favor of Official MCP servers.

if __name__ == "__main__":



    # Running the server on stdio for MCP communication
    mcp.run()
