import pytest

from data_structures.stack.array_stack import ArrayStack

def test_array_stack_is_empty():
    stack = ArrayStack()
    assert stack.is_empty() is True

def test_array_stack_push():
    stack = ArrayStack()
    assert len(stack) == 0
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert len(stack) == 3

def test_array_stack_pop():
    stack = ArrayStack()
    assert len(stack) == 0
    stack.push(1)
    stack.push(2)
    assert len(stack) == 2
    assert stack.pop() == 2
    assert len(stack) == 1

def test_array_stack_pop_with_no_item():
    stack = ArrayStack()
    with pytest.raises(IndexError) as excinfo:
        stack.pop()
    assert str(excinfo.value) == 'Stack is empty'

def test_last_item_of_array_stack():
    stack = ArrayStack()
    stack.push(10)
    assert len(stack) == 1
    assert stack.peek() == 10
    assert len(stack) == 1

def test_array_stack_peek_with_no_item():
    stack = ArrayStack()
    with pytest.raises(IndexError) as excinfo:
        stack.peek()
    assert str(excinfo.value) == 'Stack is empty'
