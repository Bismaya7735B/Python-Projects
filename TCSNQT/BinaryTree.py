class BinaryTree:
    def __init__(self,data):
        self.data=data
        self.RightChild= None
        self.LeftChild=None

def create():
    x=int(input("Enter data/(-1 for no child creation):"))
    if x==-1:
        return None
    node=BinaryTree(x)
    print(f"Enter Left child of {x}:")
    node.LeftChild=create()
    print(f"Enter Right child of {x}:")
    node.RightChild = create()

    return node

def preorder(root):
    if root is not None:
        print(f"{root.data}",end=' ')
        preorder(root.LeftChild)
        preorder(root.RightChild)

def postorder(root):
    if root is not None:
        preorder(root.LeftChild)
        preorder(root.RightChild)
        print(f"{root.data}",end=' ')

def inorder(root):
    if root is not None:
        preorder(root.LeftChild)
        print(f"{root.data}",end=' ')
        preorder(root.RightChild)


def main():
    root = create()
    print(f"\nPreorder Traversal...")
    preorder(root)

    print(f"\nPostorder Traversal...")
    postorder(root)

    print(f"\nInorder Traversal...")
    inorder(root)


if __name__=="__main__":
    main()



