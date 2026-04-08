from abc import ABC, abstractmethod

class Handler(ABC):   #abstract base class for the CoR.

    def __init__(self):
        self._next_handler = None

    def set_next(self, handler):  #links this handler to the next one in the chain.
        self._next_handler = handler
        return handler

    def handle(self, kilometers, target_unit):  #pass the request to the next handler.
        if self._next_handler:
            return self._next_handler.handle(kilometers, target_unit)
        return None