# Q39. Serialize and Deserialize a Binary Tree
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def serialize(root):
    values = []
    nodes = [root]
    index = 0

    while index < len(nodes):
        node = nodes[index]
        index += 1

        if node is None:
            values.append("None")
        else:
            values.append(str(node.value))
            nodes.append(node.left)
            nodes.append(node.right)

    return ",".join(values)


def deserialize(data):
    values = iter(data.split(","))
    root_value = next(values)

    if root_value == "None":
        return None

    root = TreeNode(int(root_value))
    nodes = [root]
    index = 0

    while index < len(nodes):
        node = nodes[index]
        index += 1
        left_value = next(values)
        right_value = next(values)

        if left_value != "None":
            node.left = TreeNode(int(left_value))
            nodes.append(node.left)

        if right_value != "None":
            node.right = TreeNode(int(right_value))
            nodes.append(node.right)

    return root


root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.right.left = TreeNode(4)
root.right.right = TreeNode(5)

serialized_tree = serialize(root)
restored_tree = deserialize(serialized_tree)

print("Serialized tree:", serialized_tree)
print("Restored root value:", restored_tree.value if restored_tree else None)
