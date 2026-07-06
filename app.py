import csv

todos = []
FILE_NAME = "todos.csv"

def add_one_task(title):
    todos.append(title)


def print_list():
    if not todos:
        print("No hay tareas pendientes.")
        return

    print("\nLista de tareas:")
    for index, task in enumerate(todos, start=1):
        print(f"{index}. {task}")
    print()


def delete_task(number_to_delete):
    try:
        index = number_to_delete - 1
        removed = todos.pop(index)
        print(f"Tarea eliminada: {removed}")
    except IndexError:
        print("Número de tarea inválido.")


def save_todos():
    with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for task in todos:
            writer.writerow([task])


def load_todos():
    global todos
    todos = []

    try:
        with open(FILE_NAME, mode="r", encoding="utf-8") as file:
            reader = csv.reader(file)
            for row in reader:
                if row:
                    todos.append(row[0])
    except FileNotFoundError:
        todos = []


def main():
    load_todos()

    while True:
        print("\n--- MENU ---")
        print("1. Ver tareas")
        print("2. Agregar tarea")
        print("3. Eliminar tarea")
        print("4. Guardar tareas")
        print("5. Cargar tareas")
        print("6. Salir")

        choice = input("Selecciona una opcion: ")

        if choice == "1":
            print_list()

        elif choice == "2":
            title = input("Escribe la tarea: ")
            add_one_task(title)

        elif choice == "3":
            print_list()
            try:
                num = int(input("Numero de tarea a eliminar: "))
                delete_task(num)
            except ValueError:
                print("Debes introducir un numero valido.")

        elif choice == "4":
            save_todos()
            print("Tareas guardadas.")

        elif choice == "5":
            load_todos()
            print("Tareas cargadas.")

        elif choice == "6":
            print("Saliendo...")
            break

        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()