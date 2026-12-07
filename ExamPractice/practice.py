class Node:
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self,new_node):
        temp = self.root
        if temp is None:
            self.root = new_node
            return

        while True:
            if new_node.data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                else:
                    temp= temp.left

            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                else:
                    temp = temp.right

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def preorder(self,rt):
        if rt is None:
            return
        else:
            print(rt.data,end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    def findminmax(self,rt):
        temp = rt

        while temp.left:
            temp = temp.left

        print(temp.data,"is lowest")

        temp = rt

        while temp.right:
            temp = temp.right

        print(temp.data,"is highest")


b = BST()
l = [20,30,40,50,60,70,10]
for i in l:
    b.insert(Node(i))
    
b.inorder(b.root)
print()
b.preorder(b.root)
print()
b.findminmax(b.root)
