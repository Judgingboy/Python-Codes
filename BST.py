class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def insert(root, val):
    if not root:
        return Node(val)
    
    if val == root.val:
        return root  # Ignore duplicates

    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)

    return root


def inorder(root):
    if not root:
        return
    inorder(root.left)
    print(root.val, end=" ")
    inorder(root.right)

def preorder(root): 
    if not root:
        return
    print(root.val, end=" ")
    preorder(root.left)    
    preorder(root.right)

def postorder(root): 
    if not root:
        return    
    postorder(root.left)    
    postorder(root.right)
    print(root.val, end=" ")


def search(root,val):
    if not root:
        return False
    if root.val == val:
        return True
    elif val < root.val:
        return search(root.left, val)
    else:
        return search(root.right, val)
    


def search_iterative(root,val):
    curr=root
    while curr:
        if curr.val==val:
            return True
        elif val<curr.val:
            curr=curr.left
        else:
            curr=curr.right
    return False

def iterative_min(root):
    if not root:
        return None
    curr=root
    while curr.left:
        curr=curr.left
    return curr.val

def min(root):
    if not root:
        return None
    if root.left is None:
        return root.val
    return min(root.left)

def max(root):
    if not root:
        return None
    if root.right is None:
        return root.val
    return max(root.right)

def iterative_max(root):
    if not root:
        return None
    curr=root
    while curr.right:
        curr=curr.right
    return curr.val

def sum(root):
    if not root:
        return 0
    total=0
    total+=root.val
    total+=sum(root.left)
    total+=sum(root.right)
    return total
# --------- DRIVER CODE ---------
values = [5, 3, 7, 2, 4, 6, 8, 8]

root = None
for v in values:
    root = insert(root, v)


print("\nPreorder traversal:",end="")
preorder(root)

print("\nInorder traversal:",end="")
inorder(root)

print("\nPostorder traversal:",end="")
postorder(root)
print()
print(search_iterative(root, 4))
print(search_iterative(root, 10))