import subprocess
import shlex

# Whitelist of authorized security tools
ALLOWED_TOOLS = [
    "nmap", "gobuster", "curl", "hydra", "nikto", 
    "dig", "nslookup", "nc", "echo", "python3", "ssh", "cat"
]

def terminal_executor(command_string: str):
    """
    Hardened tactical execution engine. 
    Prevents shell injection by using list-based execution and whitelisting.
    """
    print(f"[*] SECURE-SHELL: Validating command: {command_string}")
    
    try:
        # 1. Safely split the command string into a list of arguments
        args = shlex.split(command_string)
        if not args:
            return "SHELL ERROR: Empty command."

        base_tool = args[0].lower()

        # 2. Whitelist validation
        if base_tool not in ALLOWED_TOOLS:
            return f"SECURITY BLOCK: The tool '{base_tool}' is not authorized."

        # 3. Explicit check for malicious meta-characters as a secondary defense
        forbidden_chars = [";", "&", "|", ">", "<", "$", "`"]
        if any(char in command_string for char in forbidden_chars):
            return "SECURITY BLOCK: Malicious shell characters detected."

        # 4. Safe execution using shell=False
        # By passing a list and setting shell=False, we prevent Command Injection
        result = subprocess.check_output(
            args, 
            shell=False, 
            stderr=subprocess.STDOUT, 
            text=True, 
            timeout=1200
        )

        return f"COMMAND OUTPUT:\n{result}"

    except subprocess.TimeoutExpired:
        return "SHELL ERROR: Command timed out after 1200 seconds."
    except subprocess.CalledProcessError as e:
        return f"COMMAND ERROR (Code {e.returncode}):\n{e.output}"
    except Exception as e:
        return f"SYSTEM ERROR: {str(e)}"
