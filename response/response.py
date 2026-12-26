"""Member 3: what to block."""


def recommend(network, compromised):
    """Return the list of links (source, destination) to block.

    TODO (Member 3): currently cuts every outgoing link of an infected
    device. Instead, find the fewest cuts that protect critical devices
    with the least disruption (hint: networkx.minimum_edge_cut).
    """
    return [link for device in compromised for link in network.out_edges(device)]
