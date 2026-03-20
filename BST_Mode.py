class Node:
    def __init__(self,  val):
        self.val = val
        self.left = None
        self.right = None

def insert(root, val):
    if root is None:
        return Node(val)
    if val <=root.val:
        root.left = insert(root.left, val)
    elif val >= root.val:
        root.right = insert(root.right, val)
    return root

def mode(root):
    if root is None:
        return None

    freq = {}

    def inorder(node):
        if not node:
            return None
        inorder(node.left)
        freq[node.val]=freq.get(node.val,0)+1
        inorder(node.right)
    
    inorder(root)
    mode_value=max(freq,key=freq.get)
    return mode_value


value=list(map(int,input().split()))
root=None
for i in value:
    root=insert(root,i)

print("Mode of BST is:",mode(root))
