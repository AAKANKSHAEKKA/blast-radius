"""Member 1: the simulated network and attack paths."""
import networkx as nx

CRITICAL = ["Database"]
LINKS = [
    ("Laptop-1", "WebServer"), ("Laptop-2", "FileServer"),
    ("Laptop-3", "WebServer"), ("Laptop-3", "FileServer"),
    ("WebServer", "AppServer"), ("FileServer", "AppServer"),
    ("AppServer", "Database"),
]


def build_network():
    # TODO (Member 1): grow this to 10-15 devices
    return nx.DiGraph(LINKS)


def attack_paths(network, compromised):
    """Every route from compromised devices to critical ones."""
    paths = []
    for start in compromised:
        for target in CRITICAL:
            if start in network and start != target:
                paths += list(nx.all_simple_paths(network, start, target))
    return paths


def risk_score(paths):
    # TODO (Member 1): weigh path length and device importance
    return min(100, len(paths) * 50)
