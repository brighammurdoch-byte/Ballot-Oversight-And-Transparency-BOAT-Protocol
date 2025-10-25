from Node import Node

#Search for a value in the tree
def search(node, key):
    if node == None:
        return False
    if node.key == key:
        return True
    if node.key > key:
        return search(node.left, key)
    else:
        return search(node.right, key)
        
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

# Test search function on all inputs
for key in myList:
    print(search(tree, key))

# test the search function individualy and for false cases.
print(search(tree, 4))
print(search(tree, 8))
print(search(tree, 100))
print(search(tree, -1))