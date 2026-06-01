class StateNode:
    def __init__(self, name, guess=None):
        self.name = name
        self.guess = guess
        self.kids = []

    def add(self, *nodes):
        for n in nodes:
            self.kids.append(n)
        return self

def heuristic_ab(node, depth, alpha, beta, is_max):
    if not node.kids or depth == 0:
        return node.guess

    if is_max:
        best = -float('inf')
        for k in node.kids:
            score = heuristic_ab(k, depth - 1, alpha, beta, False)
            if score > best:
                best = score
            if best > alpha:
                alpha = best
            if beta <= alpha:
                break
        return best
    else:
        best = float('inf')
        for k in node.kids:
            score = heuristic_ab(k, depth - 1, alpha, beta, True)
            if score < best:
                best = score
            if best < beta:
                beta = best
            if beta <= alpha:
                break
        return best

top = StateNode("top", guess=10)
n1 = StateNode("n1", guess=8)
n2 = StateNode("n2", guess=12)
n3 = StateNode("n3", guess=5)
top.add(n1, n2, n3)

n1.add(StateNode("n1a", guess=15), StateNode("n1b", guess=7), StateNode("n1c", guess=9))
n2.add(StateNode("n2a", guess=11), StateNode("n2b", guess=14), StateNode("n2c", guess=12))
n3.add(StateNode("n3a", guess=4), StateNode("n3b", guess=6), StateNode("n3c", guess=2))

ans = heuristic_ab(top, 2, -float('inf'), float('inf'), True)
print("Heuristic AB answer:", ans)