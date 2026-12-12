import subprocess

ALLOWED_BINARIES = {"nmap", "curl", "wget", "whoami", "id", "uname", "ls", "cat"}

def run_authorized_command(command: list[str], timeout: int = 120) -> dict:
    if not command or command[0] not in ALLOWED_BINARIES:
        return {"error": f"Binaire non autorisé: {command[0] if command else 'vide'}"}
    for arg in command:
        if any(meta in arg for meta in ["|", ">", "<", ";", "&", "$(", "`"]):
            return {"error": f"Métacaractère shell refusé: {arg}"}
    try:
        result = subprocess.run(
            command, capture_output=True, text=True,
            timeout=timeout, shell=False  # 关键：永远不用 shell=True
        )
        return {"stdout": result.stdout, "stderr": result.stderr, "returncode": result.returncode}
    except subprocess.TimeoutExpired:
        return {"error": "Timeout"}