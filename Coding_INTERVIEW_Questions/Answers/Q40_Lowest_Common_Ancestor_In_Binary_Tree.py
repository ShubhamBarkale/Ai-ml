# Q40. Find the Lowest Common Ancestor of Two Nodes in a Binary Tree
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def find_lca(root, first_value, second_value):
    if root is None:
        return None

    if root.value == first_value or root.value == second_value:
        return root

    left_result = find_lca(root.left, first_value, second_value)
    right_result = find_lca(root.right, first_value, second_value)

    if left_result is not None and right_result is not None:
        return root

    if left_result is not None:
        return left_result
    return right_result


root = TreeNode(3)
root.left = TreeNode(5)
root.right = TreeNode(1)
root.left.left = TreeNode(6)
root.left.right = TreeNode(2)
root.right.left = TreeNode(0)
root.right.right = TreeNode(8)
root.left.right.left = TreeNode(7)
root.left.right.right = TreeNode(4)

first_value = 5
second_value = 1
values_in_tree = set()
nodes_to_check = [root]

while nodes_to_check:
    node = nodes_to_check.pop()
    values_in_tree.add(node.value)

    if node.left is not None:
        nodes_to_check.append(node.left)
    if node.right is not None:
        nodes_to_check.append(node.right)

if first_value in values_in_tree and second_value in values_in_tree:
    ancestor = find_lca(root, first_value, second_value)
else:
    ancestor = None

if ancestor is None:
    print("One or both nodes do not exist in the tree")
else:
    print("Lowest common ancestor:", ancestor.value)
