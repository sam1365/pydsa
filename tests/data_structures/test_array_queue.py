import pytest

from data_structures.queue.array_queue import (ArrayQueue,
                                               )


def test_array_is_empty():
    queue = ArrayQueue()

    assert queue.is_empty() is True


def test_queue_size():
    queue = ArrayQueue()
    assert len(queue) == 0


def test_enqueue():
    queue = ArrayQueue()
    queue.enqueue(3)
    assert queue.is_empty() is False
    assert len(queue) == 1


def test_dequeue():
    queue = ArrayQueue()
    assert queue.is_empty() is True
    queue.enqueue(3)
    queue.enqueue(4)
    queue.enqueue(5)

    assert queue.is_empty() is False
    assert len(queue) == 3
    assert queue.dequeue() == 3
    assert len(queue) == 2


def test_front_from_empty_queue():
    queue = ArrayQueue()
    with pytest.raises(IndexError) as info:
        queue.front()
    assert str(info.value) == 'Array Queue is empty'


def test_front():
    queue = ArrayQueue()
    queue.enqueue(3)
    queue.enqueue(4)
    queue.enqueue(5)

    assert queue.is_empty() is False
    assert len(queue) == 3
    assert queue.front() == 3
    assert len(queue) == 3