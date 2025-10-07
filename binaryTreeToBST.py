class Solution:
    # The given root is the root of the Binary Tree
    # Return the root of the generated BST
    def binaryTreeToBST(self, root):
        values=[]
        self.InOrder(root,values)
        values.sort()
        index=[0]
        def array_to_BST(root):
            if root is None: return
            array_to_BST(root.left)
            root.data=values[index[0]]
            index[0]+=1
            array_to_BST(root.right)
            
        array_to_BST(root)
        return root
        
    def InOrder(self, root, values):
        if root is None:
            return
        self.InOrder(root.left, values)
        values.append(root.data)
        self.InOrder(root.right, values)
 
