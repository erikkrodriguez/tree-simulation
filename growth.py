import math
growing = True
speed = []

turn = 0

class Branch:
    def __init__(self, nodes, endpoints, speed):
        self.nodes = nodes
        self.endpoints = endpoints
        self.speed = speed



def growthspeed(b: Branch) -> float:
    """Return a growth speed for branch `b`."""
    if growing:
        return math.sqrt(2) / max(1, int(b.nodes))
    return 0.0


test_branch = Branch(1, 2, 1)

def growth(b: Branch, steps: int = 20) -> None:
    for _ in range(steps):
        gs = growthspeed(b)
        b.speed += gs
        delta = max(1, int(b.speed * (b.nodes / 10)))
        b.nodes = int(b.nodes + delta)
        b.endpoints = b.nodes * 1.1
        


if __name__ == "__main__":
    growth(test_branch)
    print(test_branch.nodes)
    print(test_branch.endpoints)
