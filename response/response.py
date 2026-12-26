"""What to block."""


def recommend(network, compromised):
    """Block every outgoing link of each compromised device."""
    return [link for device in compromised for link in network.out_edges(device)]
