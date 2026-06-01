class TreeNode:
    def __init__(self, name, val=None):
        self.name = name
        self.val = val
        self.kids = []

    def add(self, *nodes):
        for n in nodes:
            self.kids.append(n)
        return self

def ab_search(node, depth, alpha, beta, is_max):
    if depth == 0 or not node.kids:
        return node.val

    if is_max:
        best = -float('inf')
        for k in node.kids:
            score = ab_search(k, depth - 1, alpha, beta, False)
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
            score = ab_search(k, depth - 1, alpha, beta, True)
            if score < best:
                best = score
            if best < beta:
                beta = best
            if beta <= alpha:
                break
        return best

root = TreeNode("root")
left = TreeNode("left")
right = TreeNode("right")
root.add(left, right)

ll = TreeNode("ll")
lr = TreeNode("lr")
left.add(ll, lr)

rl = TreeNode("rl")
rr = TreeNode("rr")
right.add(rl, rr)

lll = TreeNode("lll")
llr = TreeNode("llr")
ll.add(lll, llr)
lll.add(TreeNode("v1", 4), TreeNode("v2", 3))
llr.add(TreeNode("v3", 6), TreeNode("v4", 2))

lrl = TreeNode("lrl")
lrr = TreeNode("lrr")
lr.add(lrl, lrr)
lrl.add(TreeNode("v5", 2), TreeNode("v6", 1))
lrr.add(TreeNode("v7", 9), TreeNode("v8", 5))

rll = TreeNode("rll")
rlr = TreeNode("rlr")
rl.add(rll, rlr)
rll.add(TreeNode("v9", 3), TreeNode("v10", 1))
rlr.add(TreeNode("v11", 5), TreeNode("v12", 4))

rrl = TreeNode("rrl")
rrr = TreeNode("rrr")
rr.add(rrl, rrr)
rrl.add(TreeNode("v13", 7), TreeNode("v14", 5))
rrr.add(TreeNode("v15", 8), TreeNode("v16", 6))

ans = ab_search(root, 4, -float('inf'), float('inf'), True)
print("Alpha-Beta answer:", ans)