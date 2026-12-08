from typing import Any, Iterator

class BSTree:
    class Node:
        def __init__(self, key, val, left=None, right=None):
            self.key = key
            self.val = val
            self.left = left
            self.right = right


    def __init__(self):
        self.size = 0
        self.root = None


    def __getitem__(self, key: Any) -> Any:
        #raise NotImplementedError
        node = self.root
                
        
        
        while node is not None:
            
            if key == node.key:
                return node.val
            else:
                
                if key < node.key:
                    
            
                    node = node.left
                else:
                    node = node.right
        if node is None:
            raise KeyError
            
    

    def __setitem__(self, key: Any, val: Any) -> None:
        
        node = self.root
        if self.root is None:
            self.root = self.Node(key, val)
            self.size+=1
            return
            
        while True:
                    
            if key == node.key:
                node.val = val
                return
            else:
                        
                if key < node.key:
                    if node.left is None:
                        node.left = self.Node(key, val)
                        self.size+=1
                        return
                    
                    node = node.left

                else:
                    if node.right is None:
                        node.right = self.Node(key, val)
                        self.size+=1
                        return

                    node = node.right
        

    def __delitem__(self, key: Any) -> None:

        node = self.root
        parent = None

        if self.root is None:
            raise KeyError
        else:
            
            while node is not None:
                

                if key == node.key:
                    if node.left is None and node.right is None:
                        if parent is None:
                            self.root = None
                        elif parent.left is node:
                            parent.left = None
                        else:
                            parent.right = None
                        self.size-=1
                        return
                    elif node.left is not None and node.right is None:
                        

                        if node == self.root:
                            self.root = node.left
                        elif node == parent.left:
                            parent.left = node.left
                        else:
                            parent.right = node.left 
                        
                        
                        
                        self.size-=1
                        return
                    elif node.right is not None and node.left is None:

                        if node == self.root:
                            self.root = node.right
                        elif node == parent.right:
                            parent.right = node.right
                        else:
                            parent.left = node.right 
                        
                        
                        self.size-=1
                        return
                    else:
                        
                        successor = node.right
                        successor_parent = node
                        while successor.left is not None:
                            
                            successor_parent = successor

                            successor = successor.left

                        node.key = successor.key
                        node.val = successor.val
                        if successor == node.right:
                            node.right = successor.right
                        else:
                            successor_parent.left = successor.right

                        self.size-=1
                        return

                elif key < node.key:
                    parent = node
                    node = node.left

                elif key > node.key:
                    parent = node
                    node = node.right
        
            if node is None:
                raise KeyError
                    

            
                


    def __contains__(self, key: Any) -> bool:
        node = self.root
        while node is not None:
            if key == node.key:
                return True
            elif key < node.key:
                node = node.left
            else:
                node = node.right 
        return False


    def __len__(self) -> int:
        return self.size
    

    def __iter__(self) -> Iterator[Any]:
        def inorder(node):
            if node is not None:
                yield from inorder(node.left)
                yield node.key
                yield from inorder(node.right)

        yield from inorder(self.root)
        

    def keys(self) -> Iterator[Any]:
        for key in self:
            yield key


    def values(self) -> Iterator[Any]:
        for key in self:
            yield self[key]


    def items(self) -> Iterator[tuple[Any,Any]]:
        for key in self:
            yield (key, self[key])
