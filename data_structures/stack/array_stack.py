
class ArrayStack:

    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if len(self._data) == 0:
            raise IndexError('Stack is empty')
        return self._data.pop()

    def peek(self):
        if len(self._data) == 0:
            raise IndexError('Stack is empty')
        return self._data[-1]