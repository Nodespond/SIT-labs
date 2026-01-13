from abc import ABC, abstractmethod
from typing import List

# интерфейс пакетов
class Package(ABC):

    @abstractmethod
    def install(self) -> None:
        pass

    @abstractmethod
    def delete(self) -> None:
        pass

    @abstractmethod
    def info(self) -> None:
        pass


class SinglePackage(Package):
    def __init__(self, name: str, version: str = "1.0.0"):
        self.__name = name
        self.__version = version
        self.__dependencies = []

    def install(self) -> None:
        print(f"Установка пакета: {self.__name}-{self.__version}")

    def delete(self) -> None:
        print(f"Удаление пакета: {self.__name}-{self.__version}")

    def update(self, version: str) -> None:
        self.__version = version
        print(f"Обновляем пакет: {self.__name} до версии {version}")

    def info(self) -> None:
        dep_names = [dep.name for dep in self.__dependencies]
        dep_str = f" → [{', '.join(dep_names)}]" if dep_names else " (нет зависимостей)"
        print(f"{self.__name} v{self.__version}{dep_str}")

    def add_dependencies(self, dependency: List[Package]) -> None:
        self.__dependencies = dependency

    @property
    def dependencies(self) -> List[Package]:
        return self.__dependencies

    @property
    def name(self) -> str:
        return self.__name

    @property
    def version(self) -> str:
        return self.__version

    def __str__(self) -> str:
        return f"{self.__name}-v{self.__version}"


class CompositePackage(Package):
    def __init__(self, name: str, packages: List[Package]):
        self.__name = name
        self.__children: List[Package] = packages

    def install(self) -> None:
        print(f"Установка комплексного пакета: {self.__name}")

    def delete(self) -> None:
        print(f"Удаление комплексного пакета: {self.__name}")

    @property
    def children(self) -> List[Package]:
        return self.__children

    @property
    def name(self) -> str:
        return self.__name

    def info(self) -> None:
        print(f"Комплект: {self.__name}")
        if not self.__children:
            print(f"    (пустой)")
            return

        print(f"   Состав:")
        for i, child in enumerate(self.__children):
            child.info()

    def __str__(self) -> str:
        return f"Комплект[{self.__name}]"
