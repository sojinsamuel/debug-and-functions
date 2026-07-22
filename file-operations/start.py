from pathlib import Path
import os

print(os.getcwd())
print(Path(__file__))
print(Path(__file__).parent)


def file_path(file):
    return Path(__file__).parent / file


with open(file_path("diary980.md")) as f:
    # print(f.read()) bad for large files
    # file objects are lazy iterables
    # Reading line by line only stores a small buffer of upcoming line in memory
    # for n, line in enumerate(f, start=1):
    #     print(n, line.strip("\n"))
    pass
## When a 'with' block is entered, Python will
# inform the context manager so it can execute some
# special entrance code, when the 'with' block is
# exited, Python wil inform the context manager
# so it can execute some special exit code

## A 'with' block works with context managers
## Files are context manager

# with open(file_path("my_file.txt"), mode="wt") as f:
#     f.write("Here's some text\n")
#     f.write("Some more text\n")

path = Path(file_path("diary980.md"))
# print(path)
content = path.read_text()
# print(content)

relative = Path("diary980.md")
print("absolute path:", relative.resolve())  # Get absolute path
print(path.name, path.stem, path.suffix, path.suffixes)

print(path.parent)
print(path.relative_to(path.parent))
print(path.is_file())
print(path.is_dir())

new = Path(f"{path.parent}/sub")
new.mkdir(exist_ok=True)

print(list(path.parents))
# print(path.home())
print(Path.home())

for item in path.parent.iterdir():
    print(item.relative_to(item.parent.parent))

pattern = "*.md"
parent, grandparent, *rest = Path(__file__).parents
print(grandparent)

for x in grandparent.glob("*.py"):
    print(x)

for x in grandparent.rglob("*.py"):
    print(x)


print(path.stat().st_size)

for x in parent.walk():
    print(x)

print("#" * 42)
print(Path(__file__).parent.parent)
