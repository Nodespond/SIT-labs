from typing import List
from patterns.composite import Package, SinglePackage, CompositePackage


class PackageManager:

    def __init__(self):
        self.__installed_packages: List[Package] = []

    @property
    def installed_packages(self) -> List[Package]:
        return self.__installed_packages

    def get_install_package(self, name: str) -> Package | None:
        for package in self.__installed_packages:
            if package.name == name:
                return package
        return None

    def install_single_package(self, package: SinglePackage):
        exist_package = self.get_install_package(package.name)

        if exist_package is None:
            print(f"Установка зависимостей для {package.name}...")
            for dep in package.dependencies:
                if self.get_install_package(dep.name) is None:
                    print(f"   → Установка зависимости: {dep.name}")
                    self.install_single_package(dep)

            print(f"Установка: {package.name} версии {package.version}")
            package.install()
            self.__installed_packages.append(package)
            print(f"Пакет {package.name} версии {package.version} успешно установлен!\n")

        else:
            #если пакет установлен
            if exist_package.version == package.version:
                print(f"Пакет {package.name} версии {package.version} уже установлен.\n")
            elif exist_package.version < package.version:
                print(f"Обновление {package.name} с версии {exist_package.version} до версии {package.version}")
                print("Предупреждение: это может повлиять на совместимость других пакетов!")
                exist_package.update(package.version)
                print(f"Пакет {package.name} успешно обновлён до версии{package.version}!\n")
            else:
                print(f"Нельзя установить более старую версию пакета!\n")

    def install_composite_package(self, package: CompositePackage):
        exist_package = self.get_install_package(package.name)

        if exist_package is not None:
            print(f"Пакет '{package.name}' уже установлен.\n")
            return

        print(f"Установка пакета: {package.name}")
        print("Состав пакета:")

        for pac in package.children:
            print(f"   → {pac.name}")
            if isinstance(pac, CompositePackage):
                self.install_composite_package(pac)
            elif isinstance(pac, SinglePackage):
                self.install_single_package(pac)

        self.__installed_packages.append(package)
        print(f"\nПакет '{package.name}' успешно установлен!\n")

    def delete_single_package(self, package: SinglePackage):
        install_package = self.get_install_package(package.name)
        if install_package is None:
            print(f"Пакет {package.name} не установлен.\n")
            return

        print(f"Удаление: {package.name} версии {install_package.version}")
        install_package.delete()
        self.__installed_packages.remove(install_package)
        print(f"Пакет {package.name} удалён.\n")

    def delete_composite_package(self, package: CompositePackage):
        install_package = self.get_install_package(package.name)
        if install_package is None:
            print(f"Пакет '{package.name}' не установлен.\n")
            return

        print(f"Удаление пакета: {package.name}")
        #удаляем рекурсивно дочерние пакеты
        for child in package.children:
            if isinstance(child, SinglePackage):
                self.delete_single_package(child)
            elif isinstance(child, CompositePackage):
                self.delete_composite_package(child)

        install_package.delete()
        self.__installed_packages.remove(install_package)
        print(f"Пакет '{package.name}' полностью удалён.\n")

    def info(self):
        print("Установленные пакеты:")

        if not self.__installed_packages:
            print("   нет пакетов   ")
        else:
            for pkg in self.__installed_packages:
                pkg.info()

    def update_package(self, package: SinglePackage):
        installed = self.get_install_package(package.name)
        if installed is None:
            print(f"Пакет {package.name} не установлен.\n")
            return

        if not isinstance(installed, SinglePackage):
            print("Обновлять можно только одиночные пакеты!\n")
            return

        if self.compare_versions(package.version,installed.version) == -1:
            print(f"Нельзя установить версию ниже или равную текущей!\n")
            return
        if self.compare_versions(package.version,installed.version) == 0:
            print(f"Данная версия уже установлена!\n")
            return

        print(f"Обновление пакета {package.name} с версии {installed.version} до {package.version}")
        print("Предупреждение: это может повлиять на совместимость других пакетов!")
        installed.update(package.version)
        print(f"Пакет {package.name} обновлён до версии {package.version}!\n")

    @staticmethod
    def compare_versions(version1: str, version2: str) -> int:
        version_list1 = version1.split('.')
        version_list2 = version2.split('.')

        for i in range(3):
            num1 = int(version_list1[i])
            num2 = int(version_list2[i])

            if num1 < num2:
                return -1
            elif num1 > num2:
                return 1
        return 0





