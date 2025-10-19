import psutil

def get_cpu_usage() -> float:
    """
    Retourne le pourcentage d'utilisation du CPU.
    
    Returns:
        float: Pourcentage d'utilisation du CPU.
    """
    return psutil.cpu_percent(interval=1)

def get_memory_info() -> dict:
    """
    Retourne les informations sur l'utilisation de la mémoire (RAM).
    
    Returns:
        dict: Un dictionnaire avec total, used, free, et percent.
    """
    memory = psutil.virtual_memory()
    return {
        "total": memory.total,
        "used": memory.used,
        "free": memory.free,
        "percent": memory.percent
    }

def get_disk_usage(path: str = '/') -> dict:
    """
    Retourne les informations sur l'utilisation du disque pour un chemin donné.
    
    Args:
        path (str): Le chemin du disque à vérifier (par défaut, la racine '/').
        
    Returns:
        dict: Un dictionnaire avec total, used, free, et percent.
    """
    disk = psutil.disk_usage(path)
    return {
        "total": disk.total,
        "used": disk.used,
        "free": disk.free,
        "percent": disk.percent
    }

def check_system_health():
    """
    Vérifie l'état du système et retourne un rapport simple.
    """
    cpu = get_cpu_usage()
    mem = get_memory_info()['percent']
    disk = get_disk_usage()['percent']
    
    print(f"--- System Health Report ---")
    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {mem}%")
    print(f"Disk Usage: {disk}%")
    print(f"--------------------------")

    if cpu > 80:
        print("ALERT: CPU usage is high!")
    if mem > 85:
        print("ALERT: Memory usage is high!")
    if disk > 90:
        print("ALERT: Disk space is almost full!")