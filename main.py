from walker import walk, show_path
from pathlib import Path

visited_path = []
visited_path.append(Path.cwd())
show_path(visited_path)
walk(visited_path)
