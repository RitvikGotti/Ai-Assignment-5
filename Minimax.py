class Node:
    def __init__(self, name, val=None):
        self.name = name
        self.val = val
        self.kids = []

    def add(self, *nodes):
        for n in nodes:
            self.kids.append(n)
        return self

def minimax(node, depth, is_max):
    if depth == 0 or not node.kids:
        return node.val

    if is_max:
        best = -float('inf')
        for k in node.kids:
            score = minimax(k, depth - 1, False)
            if score > best:
                best = score
        return best
    else:
        best = float('inf')
        for k in node.kids:
            score = minimax(k, depth - 1, True)
            if score < best:
                best = score
        return best

root = Node("root")
a = Node("a")
b = Node("b")
c = Node("c")
root.add(a, b, c)

a1 = Node("a1")
a2 = Node("a2")
a.add(a1, a2)
a1.add(Node("a1x", 10), Node("a1y", 15))
a2.add(Node("a2x", 20), Node("a2y", 5))

b1 = Node("b1")
b2 = Node("b2")
b.add(b1, b2)
b1.add(Node("b1x", 30), Node("b1y", 2))
b2.add(Node("b2x", -5), Node("b2y", 8))

c1 = Node("c1")
c2 = Node("c2")
c.add(c1, c2)
c1.add(Node("c1x", 50), Node("c1y", 40))
c2.add(Node("c2x", -10), Node("c2y", -20))

ans = minimax(root, 3, True)
print("Minimax answer:", ans)