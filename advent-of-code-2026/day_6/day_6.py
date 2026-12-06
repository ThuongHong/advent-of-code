from collections import defaultdict

def parse(lines):
    adj = defaultdict(set)

    for line in lines:
        source, targets = line.strip().split('-')

        for target in targets.split(','):
            adj[source].add(target)
            adj[target].add(source)

    return adj

def part_1(lines):
    adj = parse(lines)

    # Remove corners and edges until there are no more left -> Find the center
    while True:
        corners = [k for k, v in adj.items() if len(v) == 2]
        edges = [k for k, v in adj.items() if len(v) == 3]

        if not corners and not edges:
            break

        for corner in corners:
            for neighbor in adj[corner]:
                adj[neighbor].remove(corner)

            del adj[corner]

        for edge in edges:
            for neighbor in adj[edge]:
                adj[neighbor].remove(edge)

            del adj[edge]


    res = adj.keys()
    print("Part 1:", res)


if __name__ == "__main__":
    with open("day_6.txt") as f:
        lines = f.readlines()


    part_1(lines)
    