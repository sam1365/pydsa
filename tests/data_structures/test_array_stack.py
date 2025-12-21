from data_structures.stack.array_stack import ArrayStack

def test_array_stack_is_empty():
    stack = ArrayStack()
    assert len(stack) == 0

def test_array_stack_push():
    stack = ArrayStack()
    assert len(stack) == 0
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert len(stack) == 3
