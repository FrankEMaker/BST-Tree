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
        raise NotImplementedError
    

    def __setitem__(self, key: Any, val: Any) -> None:
        raise NotImplementedError
        

    def __delitem__(self, key: Any) -> None:
        raise NotImplementedError


    def __contains__(self, key: Any) -> bool:
        raise NotImplementedError


    def __len__(self) -> int:
        return self.size
    

    def __iter__(self) -> Iterator[Any]:
        raise NotImplementedError


    def keys(self) -> Iterator[Any]:
        raise NotImplementedError


    def values(self) -> Iterator[Any]:
        raise NotImplementedError


    def items(self) -> Iterator[tuple[Any,Any]]:
        raise NotImplementedError
