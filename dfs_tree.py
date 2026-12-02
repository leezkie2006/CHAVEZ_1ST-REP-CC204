class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def build_tree(letters):
    nodes = [Node(ch) for ch in letters]
    for i in range(len(nodes)):
        left = 2 * i + 1
        right = 2 * i + 2
        if left < len(nodes):
            nodes[i].left = nodes[left]
        if right < len(nodes):
            nodes[i].right = nodes[right]
    return nodes[0]


def pre_order(node, result):
    if node is None:
        return
    result.append(node.value)
    pre_order(node.left, result)
    pre_order(node.right, result)


def in_order(node, result):
    if node is None:
        return
    in_order(node.left, result)
    result.append(node.value)
    in_order(node.right, result)


def post_order(node, result):
    if node is None:
        return
    post_order(node.left, result)
    post_order(node.right, result)
    result.append(node.value)


if __name__ == "__main__":
    name = "JHONLEECHAVEZ"
    root = build_tree(list(name))

    pre, ino, post = [], [], []
    pre_order(root, pre)
    in_order(root, ino)
    post_order(root, post)

    print("PreOrder :", ", ".join(pre))
    print("InOrder  :", ", ".join(ino))
    print("PostOrder:", ", ".join(post))