from .errors import EmptyQueueError


class Queue:
    def __init__(self):
        self._items = []

    def enqueue(self, num) -> None:
        self._items.append(num)

    def dequeue(self) -> None:
        if not self._items:
            raise EmptyQueueError()

        return self._items.pop(0)

    def peek(self):
        if not self._items:
            raise EmptyQueueError()

        return self._items[0]

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return len(self._items) != 0
