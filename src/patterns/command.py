from abc import ABC, abstractmethod
from typing import List
from .composite import Package, CompositePackage, SinglePackage

# интерфейс команд общий
class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        pass


class Install(Command):
    def __init__(self, manager, package: Package):
        self.__package = package
        self.__manager = manager

    def execute(self) -> None:
        if isinstance(self.__package, CompositePackage):
            self.__manager.install_composite_package(self.__package)
        elif isinstance(self.__package, SinglePackage):
            self.__manager.install_single_package(self.__package)


class Delete(Command):
    def __init__(self, manager, package: Package):
        self.__package = package
        self.__manager = manager

    def execute(self) -> None:
        if isinstance(self.__package, CompositePackage):
            self.__manager.delete_composite_package(self.__package)
        elif isinstance(self.__package, SinglePackage):
            self.__manager.delete_single_package(self.__package)


class Update(Command):
    def __init__(self, manager, package: Package, version: str):
        self.__package = package
        self.__version = version
        self.__manager = manager

    def execute(self) -> None:
        if isinstance(self.__package, CompositePackage):
            print(f"Передан комплексный пакет, невозможно обновить")
        elif isinstance(self.__package, SinglePackage):
            self.__manager.update_package(self.__package)


class Info(Command):
    def __init__(self, manager):
        self.__manager = manager

    def execute(self) -> None:
        self.__manager.info()


class CommandInvoker:
    def __init__(self):
        self.__history: List[Command] = []

    def execute_command(self, command: Command) -> None:
        command.execute()
        self.__history.append(command)

    def get_history(self) -> List[Command]:
        return self.__history.copy()