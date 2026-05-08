import os


def show_path(visited_path: list):
    clear_screen()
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
        name = format_fixed_width(item.name)

        # 📁 Folder info
        if item.is_dir():
            try:
                count = len(list(item.iterdir()))
                extra = f"{count} items"
            except PermissionError:
                extra = "no access"

        # 📄 File info
        else:
            size = item.stat().st_size
            extra = format_size(size)

        print(f"{index + 1}. {icon} {name}  ({extra})")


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


def clear_screen():
    try:
        os.system("cls" if os.name == 'nt' else "clear")
    except:
        print("Failed to clear the screen")


def format_size(size_bytes: int):

    if size_bytes < 1024:
        return f"{size_bytes} B"

    elif size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.1f} KB"

    elif size_bytes < 1024 ** 3:
        return f"{size_bytes / (1024 ** 2):.1f} MB"

    else:
        return f"{size_bytes / (1024 ** 3):.1f} GB"


def format_fixed_width(name: str, width: int = 63) -> str:

    if len(name) == width:
        return name

    if len(name) < width:
        return name + " " * (width - len(name))

    # too long → keep start + end, middle "..."
    keep = width - 3

    left = keep // 2
    right = keep - left

    return name[:left] + "..." + name[-right:]
