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



