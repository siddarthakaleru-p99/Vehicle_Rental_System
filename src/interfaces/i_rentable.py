from abc import ABC, abstractmethod


class IRentable(ABC):

    @abstractmethod
    def is_available(self):
        pass

    @abstractmethod
    def mark_rented(self):
        pass

    @abstractmethod
    def mark_returned(self):
        pass
