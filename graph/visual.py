"""Member 4: how the network looks."""


def to_dot(network, compromised, paths, blocked):
    """TODO (Member 4): highlight attack paths, add a legend,
    and improve colours and layout."""
    lines = ["digraph {", "rankdir=LR;", "node [shape=box, style=filled, fillcolor=white];"]
    for node in network.nodes:
        colour = "salmon" if node in compromised else "white"
        lines.append(f'"{node}" [fillcolor={colour}];')
    for a, b in network.edges:
        style = "dashed" if (a, b) in blocked else "solid"
        lines.append(f'"{a}" -> "{b}" [style={style}];')
    return "\n".join(lines + ["}"])
