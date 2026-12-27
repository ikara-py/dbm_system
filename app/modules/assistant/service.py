from abc import ABC, abstractmethod


class AssistantService(ABC):

    @abstractmethod
    def ask(self, message: str) -> str:
        pass