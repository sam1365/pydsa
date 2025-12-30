
class ArrayQueue:
    def __init__(self):
        self._data = []
        self._size = 0
        self._front = 0

    def __len__(self):
        """
        Return the number of elements in the queue.
        """

        return self._size

    def is_empty(self):
        """
        Check if queue is empty.

        Returns:
            bool: True if queue is empty, False otherwise.
        """

        return len(self._data) == 0

    def enqueue(self, e):
        """
        Insert element e into the queue.

        Args:
            e: element to be added to the queue.
        """

        if self.is_empty():
            self._front = 0
            self._data.append(e)
        else:
            self._data.append(e)
        self._size += 1


