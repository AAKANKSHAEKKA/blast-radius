"""The simulated network and attack paths."""
import networkx as nx

# How valuable each critical device is
CRITICAL = {"Database": 70, "BackupServer": 40}

LINKS = [
    ("Laptop-1", "WebServer"), ("Laptop-2", "FileServer"),
    ("Laptop-3", "WebServer"), ("Laptop-3", "FileServer"),
    ("Laptop-4", "MailServer"), ("Admin-PC", "AuthServer"),
    ("WebServer", "AppServer"), ("FileServer", "AppServer"),
    ("FileServer", "BackupServer"), ("MailServer", "AuthServer"),
    ("AppServer", "Database"), ("AuthServer", "Database"),
]


def build_network():
    return nx.DiGraph(LINKS)


def attack_paths(network, compromised):
    """Every route from compromised devices to critical ones."""
    paths = []
    for start in compromised:
        for target in CRITICAL:
            if start in network and target in network and start != target:
                paths += list(nx.all_simple_paths(network, start, target))
    return paths


def risk_score(paths):
    """0-100: closer, more valuable and more reachable targets score higher."""
    score = 0
    for target, value in CRITICAL.items():
        routes = [p for p in paths if p[-1] == target]
        if routes:
            hops = min(len(p) for p in routes) - 1
            closeness = max(0.3, 1 - 0.1 * (hops - 1))
            score += value * closeness + 4 * (len(routes) - 1)
    return min(100, round(score))
