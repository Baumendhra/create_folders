import os
import re

TREE = """
tree structure
"""

def get_depth(line):
    # Split before ├── or └──
    parts = re.split(r"├──|└──", line)
    prefix = parts[0]
    # Every 4 chars in prefix = one level
    return len(prefix) // 4

def get_name(line):
    return re.sub(r".*(├──|└──)", "", line).strip()

def create_from_tree(tree_text):
    stack = []

    for line in tree_text.strip().splitlines():
        if not line.strip():
            continue

        # Root folder (no ├── or └──)
        if "├──" not in line and "└──" not in line:
            root = line.strip().rstrip("/")
            os.makedirs(root, exist_ok=True)
            stack = [root]
            continue

        depth = get_depth(line)
        name = get_name(line)

        stack = stack[: depth + 1]
        path = os.path.join(*stack, name.rstrip("/"))

        if name.endswith("/"):
            os.makedirs(path, exist_ok=True)
            stack.append(name.rstrip("/"))
        else:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            open(path, "w").close()

create_from_tree(TREE)
print("✅ Hierarchical folder & file structure created correctly")
