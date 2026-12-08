from abc import ABC, abstractmethod

class Processor(ABC):
    @abstractmethod
    def process(self, text: str) -> str:
        """Return the transformed text."""

    def describe(self) -> str:
        return f"{type(self).__name__}"


Processor()          # TypeError: Can't instantiate abstract class Processor
