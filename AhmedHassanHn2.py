class Stack:
    def __init__(self):
        # Use a Python list internally to store elements
        self._items = []

    def push(self, item):
        # Add item to the top of the stack
        self._items.append(item)

    def pop(self):
        # Remove and return the top item of the stack
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self):
        # Return the top item without removing it
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        # Check if the stack is empty
        return len(self._items) == 0

    def size(self):
        # Return the number of items in the stack
        return len(self._items)
