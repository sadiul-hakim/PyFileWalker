import curses
from pathlib import Path
import os


def draw(stdscr, current_path, items, selected):

    stdscr.clear()

    stdscr.addstr(0, 0, f"📁 {current_path}")

    if not items:
        stdscr.addstr(2, 0, "Empty folder")

    for i, item in enumerate(items):

        icon = "📁" if item.is_dir() else "📄"

        if i == selected:
            stdscr.addstr(i + 2, 0, f"> {icon} {item.name}", curses.A_REVERSE)
        else:
            stdscr.addstr(i + 2, 0, f"  {icon} {item.name}")

    stdscr.refresh()


def filewalker(stdscr):

    curses.curs_set(0)

    path_stack = [Path.cwd()]
    selected = 0

    while True:

        current = path_stack[-1]
        items = list(current.iterdir())

        draw(stdscr, current, items, selected)

        key = stdscr.getch()

        # EXIT
        if key == ord('q'):
            break

        # UP
        elif key == curses.KEY_UP:
            selected = max(0, selected - 1)

        # DOWN
        elif key == curses.KEY_DOWN:
            selected = min(len(items) - 1, selected + 1)

        # ENTER
        elif key == 10:  # Enter key

            if not items:
                continue

            chosen = items[selected]

            if chosen.is_dir():
                path_stack.append(chosen)
                selected = 0

            else:
                os.startfile(chosen)

        # BACKSPACE
        elif key == 127 or key == curses.KEY_BACKSPACE:

            if len(path_stack) > 1:
                path_stack.pop()
                selected = 0


curses.wrapper(filewalker)
