"""Draw the network and highlight attack paths."""


def to_dot(network, compromised, paths, blocked):
    attacked = {link for p in paths for link in zip(p, p[1:])}
    lines = ["digraph {", "rankdir=LR;",
             "node [shape=box, style=filled, fillcolor=white];"]
    for node in network.nodes:
        colour = "salmon" if node in compromised else "white"
        lines.append(f'"{node}" [fillcolor={colour}];')
    for a, b in network.edges:
        if (a, b) in blocked:
            look = "style=dashed, color=gray"
        elif (a, b) in attacked:
            look = "color=red, penwidth=2.5"
        else:
            look = "color=black"
        lines.append(f'"{a}" -> "{b}" [{look}];')
    return "\n".join(lines + ["}"])