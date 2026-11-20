class Node:
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
            return

        current = self.root
        while True:
            if new_node.data < current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            elif new_node.data > current.data:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right
            else:
                return

    def search(self, value):
        current = self.root
        while current is not None:
            if value == current.data:
                return current
            current = current.left if value < current.data else current.right
        return None

    def inorder(self):
        values = []

        def traverse(node):
            if node is None:
                return
            traverse(node.left)
            values.append(node.data)
            traverse(node.right)

        traverse(self.root)
        return values

b1 = BST()
b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(45))
b1.insert(Node(0))
b1.insert(Node(56))
b1.insert(Node(65))
print(b1.inorder())