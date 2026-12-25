import pytest
from algopack.errors import EmptyQueueError
from algopack.queue import Queue


def test_fifo():
    q = Queue()

    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)

    assert q.dequeue() == 10
    assert q.dequeue() == 20
    assert q.dequeue() == 30


def test_peek():
    q = Queue()
    q.enqueue(10)

    assert q.peek() == 10
    assert len(q) == 1


def test_len():
    q = Queue()

    assert len(q) == 0

    q.enqueue(10)
    q.enqueue(20)

    assert len(q) == 2

    q.dequeue()

    assert len(q) == 1


def test_bool():
    q = Queue()

    assert not bool(q)

    q.enqueue(10)

    assert bool(q)

    q.dequeue()

    assert not bool(q)


def test_empty_dequeue_raises():
    q = Queue()

    with pytest.raises(EmptyQueueError):
        q.dequeue()


def test_empty_peek_raises():
    q = Queue()

    with pytest.raises(EmptyQueueError):
        q.peek()


def test_dequeue_after_empty_raises():
    q = Queue()

    q.enqueue(10)
    q.dequeue()

    assert len(q) == 0

    with pytest.raises(EmptyQueueError):
        q.dequeue()
