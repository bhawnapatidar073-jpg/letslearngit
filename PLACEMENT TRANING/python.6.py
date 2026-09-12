
# Binary tree and binary search tree . 
#  Binary tree
# insertion in the binary tree 
#              leedcode 226 :- invert binart tree 

class solution:
    def invertTree(self , root):
        if root is None:
            return None 
    
        # put the swap condition here 
        root.left , root.right = root.right , root.left   

        self.invertTree(root.left)

        self.invertTree(root.right)


        return root 
    

