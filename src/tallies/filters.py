from abc import ABC

from tallies.priority import Priority

class Filter(ABC):
    def __init__(self) -> None:
        super().__init__()

class FilterPriority(Filter):
    def __init__(self, value: Priority) -> None:
        super().__init__()
        self.value: Priority = value

class FilterProjects(Filter):
    def __init__(self, value: str) -> None:
        super().__init__()
        self.value: str = value

class FilterContexts(Filter):
    def __init__(self, value: str) -> None:
        super().__init__()
        self.value: str = value

class FilterTags(Filter):
    def __init__(self, key: str, value: str) -> None:
        super().__init__()
        self.key: str = key
        self.value: str = value

class FilterHidden(Filter):
    def __init__(self, value: bool) -> None:
        super().__init__()
        self.value: bool = value

# class Filter(Enum):
#     PRIORITY = 0
#     PROJECTS = 1
#     CONTEXTS = 2
#     TAGS = 3
#     HIDDEN = 4