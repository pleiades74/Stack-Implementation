# Stack-Implementation

## Overview
This project implements a **Stack** data structure using Python lists.  
A stack follows the **LIFO** (Last In, First Out) principle.

## Features
- `push(item)` → add element
- `pop()` → remove top element
- `peek()` → view top element
- `is_empty()` → check if empty
- `size()` → get stack length

## Example Usage
```python
stack = Stack()
stack.push(10)
stack.push(20)
print(stack.peek())   # 20
print(stack.pop())    # 20
