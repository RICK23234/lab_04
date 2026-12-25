class AlgoPackError(Exception):
    pass


class InvalidTypeError(AlgoPackError):
    def __init__(self):
        super().__init__("Числа должны быть целыми")


class EmptyQueueError(AlgoPackError):
    def __init__(self):
        super().__init__("очередь пустая")
