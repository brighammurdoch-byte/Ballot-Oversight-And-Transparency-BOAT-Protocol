from Node import Node

# Insert an item into the tree
def insert(node, key):
    if node == None:
        return Node(key)

    if key >= node.key:
        node.right = insert(node.right, key)
    else:
        node.left = insert(node.left, key)

    return node

# Initialize tree
myList = [5, 3, 20, 4, 9, 11]
tree = None

# Call function to add each item to list
for key in myList:
    tree = insert(tree, key)