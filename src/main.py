from package_manager import *
from patterns.command import *
from patterns.composite import *

def main():
    manager = PackageManager()
    invoker = CommandInvoker()

    python = SinglePackage("python", "3.14")
    pip = SinglePackage("pip", "21.0.0")
    numpy = SinglePackage("numpy", "1.21.0")
    pandas = SinglePackage("pandas", "1.3.0")
    flask = SinglePackage("flask", "2.0.0")
    django = SinglePackage("django", "3.3.0")

    pandas.add_dependencies([numpy, python])
    flask.add_dependencies([python])
    django.add_dependencies([python])

    # делаем комплексные пакеты
    data_science = CompositePackage("data-science", [
        python, pip, numpy, pandas
    ])

    web_dev = CompositePackage("web-dev", [
        python, flask, django
    ])

    packages = {
        "python": python,
        "pip": pip,
        "numpy": numpy,
        "pandas": pandas,
        "flask": flask,
        "django": django,
        "data-science": data_science,
        "web-dev": web_dev
    }

    while True:
        print("\nМеню:")
        print("1) Установить пакет")
        print("2) Удалить пакет")
        print("3) Обновить пакет")
        print("4) Список установленных пакетов")
        print("5) Выход\n")

        choice = input("Выберите действие (1-5): ").strip()

        if choice == "1":
            print("\nДоступные пакеты:")
            for key in packages:
                print(f"-{key}")
            name = input("\nВведите имя пакета для установки: ").strip()
            if name in packages:
                cmd = Install(manager, packages[name])
                invoker.execute_command(cmd)
            else:
                print("Пакет не найден!")

        elif choice == "2":
            name = input("\nВведите имя пакета для удаления: ").strip()
            if name in packages:
                cmd = Delete(manager, packages[name])
                invoker.execute_command(cmd)
            else:
                print("Пакет не найден!")

        elif choice == "3":
            name = input("\nВведите имя одиночного пакета для обновления: ").strip()
            if name not in packages or not isinstance(packages[name], SinglePackage):
                print("Можно обновлять только одиночные пакеты!")
            else:
                version = input(f"Текущая версия {packages[name].version}. Новая версия: ").strip()
                temp_pkg = SinglePackage(name, version)
                cmd = Update(manager, temp_pkg, version)
                invoker.execute_command(cmd)

        elif choice == "4":
            cmd = Info(manager)
            invoker.execute_command(cmd)

        elif choice == "5":
            print("Выход...")
            break

        else:
            print("Неверный выбор. Попробуйте снова.")

    return


if __name__ == "__main__":
    main()