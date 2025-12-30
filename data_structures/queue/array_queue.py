
class ArrayQueue:
    def __init__(self):
        self._data = []



    def is_empty(self):
        """
        Check if queue is empty.

        Returns:
            bool: True if queue is empty, False otherwise.
        """

        return len(self._data) == 0


