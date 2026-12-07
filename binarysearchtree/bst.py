class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self,data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:
            if data < current.data:

                if current.left is None:
                    current.left = new_node
                    return

                current = current.left

            else:
                if current.right is None:
                    current.right = new_node
                    return

                current = current.right
    def inorder(self,root):
        if root is None:
            return

        self.inorder(root.left)
        print(root.data, end=" ")
        self.inorder(root.right)

    def preorder(self,root):
        if root is None:
            return
    
        print(root.data, end=" ")
        self.preorder(root.left)
        self.preorder(root.right)

    def postorder(self,root):
        if root is None:
            return
    
        self.postorder(root.left)
        self.postorder(root.right)
        print(root.data, end=" ")
    

        
b = BST()

value = [10,30,35,32,123,12,11,56,98]

for i in value:
    b.insert(i)

b.inorder(b.root)
        