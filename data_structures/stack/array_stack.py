"""
Define ArrayStack Class
"""

from typing import (Any,
                    List)

class ArrayStack:
    """
    Array Stack implementation based on LIFO

    Attributes:
        _data(list): List that contains all item of the array stack.

    Methods:
        push(item): Push an item to the top of the stack.
        pop(item): Pop an item from the top of the stack.
        peek(): Return the item at the top of the stack.
        is_empty(): Check if the stack is empty.
    """

    def __init__(self) -> None:
        """
        Initialize an empty stack.
        """

        self._data: List[Any] = []

    def __len__(self) -> int:
        """
        Returns the size of the stack.
        """

        return len(self._data)

    def is_empty(self) -> bool:
        """
        Check if the stack is empty.
        """

        return len(self._data) == 0

    def push(self, item: Any) -> None:
        """
        Push an item to the top of the stack.

        Args:
            item: Item to be pushed into the stack.
        """

        self._data.append(item)

    def pop(self) -> Any:
        """
        Pop an item from the top of the stack.

        Returns:
            The item at the top of the stack.
        Raises:
            IndexError: If the stack is empty.
        """

        if self.is_empty():
            raise IndexError('Stack is empty')
        return self._data.pop()

    def peek(self) -> Any:
        """
        Return the item at the top of the stack.

        Raises:
            IndexError: If the stack is empty.
        """

        if self.is_empty():
            raise IndexError('Stack is empty')
        return self._data[-1]
