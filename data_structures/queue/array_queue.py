"""
Define ArrayStack Class
"""

from typing import (
                    Iterator,
                    Generic,
                    TypeVar,
                    Optional,
                    )

T = TypeVar('T')


class ArrayQueue(Generic[T]):
    """
    Array Queue implementation based on FIFO
    """

    DEFAULT_CAPACITY = 10

    def __init__(self) -> None:
        """
        Initialize an empty ArrayQueue
        """

        self._data: list[Optional[T]] = [None] * ArrayQueue.DEFAULT_CAPACITY
        self._size: int = 0
        self._front: int = 0

    def __len__(self) -> int:
        """
        Return the number of elements in the queue.
        """

        return self._size

    def __iter__(self) -> Iterator[T]:
        """
        Iterate over the elements in the queue.
        """

        for i in range(self._size):
            index = (self._front + i) % len(self._data)
            yield self._data[index]

    def is_empty(self) -> bool:
        """
        Check if queue is empty.

        Returns:
            bool: True if queue is empty, False otherwise.
        """

        return self._size == 0

    def enqueue(self, e: T) -> None:
        """
        Insert element e into the queue.

        Args:
            e: element to be added to the queue.


        Note:
            First check if queue is full then increase size of _data.
        """

        if self._size == len(self._data):
            self._resize(2 * len(self._data))

        index = (self._front + self._size) % len(self._data)
        self._data[index] = e
        self._size += 1


    def dequeue(self) -> T:
        """
        Remove and return front element from the queue.
        Resize queue if necessary.
        """

        if self.is_empty():
            raise IndexError('Array Queue is empty')
        front = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)
        self._size -= 1
        if 0 < self._size <= len(self._data) // 4 and len(self._data) > ArrayQueue.DEFAULT_CAPACITY:
            new_capacity = max(ArrayQueue.DEFAULT_CAPACITY, len(self._data) // 2)
            self._resize(capacity=new_capacity)
        return front

    def front(self) -> T:
        """
        Return the front element without removing it.
        """

        if self.is_empty():
            raise IndexError('Array Queue is empty')
        return self._data[self._front]

    def _resize(self, capacity: int) -> None:
        """
        Resize the queue to the given capacity.

        Args:
            capacity (int): New capacity of the queue.
        """

        current_data = self._data
        self._data = [None] * capacity
        for i in range(self._size):
            self._data[i] = current_data[(self._front + i) % len(current_data)]
        self._front = 0

    def clear(self) -> None:
        """
        Remove all elements from the queue.
        """

        self._data = [None] * ArrayQueue.DEFAULT_CAPACITY
        self._size = 0
        self._front = 0
