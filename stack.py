class Stack:
    def __init__(self):
        # Initialize an empty list to store stack elements
        self.items = []

    def is_empty(self):
        # Returns True if stack is empty
        return len(self.items) == 0

    def push(self, item):
        # Adds an element to the top of the stack
        self.items.append(item)

    def pop(self):
        # Removes and returns the top element of the stack
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self.items.pop()

    def peek(self):
        # Returns the top element without removing it
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self.items[-1]

    def size(self):
        # Returns the number of elements in the stack
        return len(self.items)


if __name__ == "__main__":
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.push(30)
    print("Top element:", stack.peek())  # 30
    print("Stack size:", stack.size())   # 3
    print("Popped element:", stack.pop())  # 30
    print("Is stack empty?", stack.is_empty())  # False
