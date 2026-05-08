import os


def show_path(visited_path: list):
    path = visited_path[len(visited_path)-1]
    print(path)
    path_list = list(path.iterdir())
    if len(path_list) == 0:
        print("\n📁 Empty folder, Press 0 to go back.")
        index = take_path_input(0)
        visited_path.pop()
        show_path(visited_path)
        return

    for index, item in enumerate(path_list):
        icon = "📁" if item.is_dir() else "📄"
        print(f"{index+1}. {icon} {item.name}")


def walk(visited_path: list):

    while True:
        try:
            path_list = list(visited_path[len(visited_path)-1].iterdir())
            index = take_path_input(len(path_list))
            if index == -1:
                break

            if index == 0:
                if len(visited_path) == 1:
                    continue

                visited_path.pop(len(visited_path)-1)
                show_path(visited_path)
            else:
                selected = path_list[index-1]
                if selected.is_file():
                    os.startfile(selected)
                    continue
                visited_path.append(selected)
                show_path(visited_path)

        except:
            print("Invalid Input!")


def take_path_input(max: int):
    try:
        user_input = input(": ")
        if user_input == 'q' or user_input == 'exit':
            return -1

        value = int(user_input)
        if value < 0 or value > max:
            print("Invalid Input!")
            return take_path_input(max)
        else:
            return value
    except:
        print("Invalid Input!")
        return take_path_input()
