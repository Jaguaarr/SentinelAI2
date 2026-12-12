# N'oubliez pas de créer un fichier __init__.py vide dans le dossier "skills"
# et dans "reconnaissance" s'ils n'existent pas, pour que Python reconnaisse les modules.
from executor.command_runner import run_authorized_command

def nmap_scan(target: str, ports: str = "1-1000") -> dict:
    cmd = ["nmap", "-p", ports, "-sV", "--open", target]
    return run_authorized_command(cmd, timeout=300)