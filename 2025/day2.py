# NOTE: Part A
# with open("input.txt", "r") as f:
#     line = f.readline()
#
# line = line.split(",")
#
# ans = 0
# for ranges_tuple in line:
#     start, end = ranges_tuple.split("-")
#     for i in range(int(start), int(end) + 1):
#         i_chars = str(i)
#         len_i = len(i_chars)
#         # Odd numbers are ruled out.
#         if len_i % 2 != 0:
#             continue
#         half = int(len_i / 2)
#         left = i_chars[0:half]
#         right = i_chars[half:len_i]
#         if left == right:
#             ans += i
#
# print(f"Answer = {ans}")

# NOTE: Part B
with open("input.txt", "r") as f:
    line = f.readline()

line = line.split(",")

ans = 0
for ranges_tuple in line:
    start, end = ranges_tuple.split("-")
    for i in range(int(start), int(end) + 1):
        i_chars = str(i)
        len_i = len(i_chars)
        for size in range(1, (len_i // 2) + 1):
            if len_i % size != 0:
                continue

            sub = i_chars[0:size]
            multi = len_i // size
            x = sub * multi
            if x == i_chars:
                ans += i
                break

print(f"Answer = {ans}")
