from pathlib import Path

path = Path(__file__)
text_file = path.parent / "my_file3.txt"
# f = open(text_file)
# print(f.read())
# f.seek(0)
# print(f.read())
with open(text_file, mode="rb") as f:
    f.seek(17)
    content = f.read()
    # print(content)

numbers_file = path.parent / "readings.txt"

file = open(numbers_file, mode="rb")
print(file.read())
print("-" * 20)
res = file.seek(16, 0)
print(res)
# content = file.read()
# print(content)
print("-" * 20)
file.seek(-16, 1)
print(file.read())
print(file.tell())

first_text_file = path.parent / "my_file.txt"
# with open(first_text_file) as f:
#     first_two = []
#     for n, line in enumerate(f, start=1):
#         first_two.append(line)
#         if n >= 2:
#             break
#     stopped_at = f.tell()

f = open(first_text_file, mode="rb")
print(f)
f = open(first_text_file, mode="rt")
print(f.buffer)
