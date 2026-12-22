def to_octal(x):
    if not x:
        return 0
    ret = ''
    while x:
        ret += str(x % 8)
        x //= 8
    return int(ret[::-1])

# print(to_octal(123))
# print(to_octal(173))

test_operations = [
    lambda x: x * 10 + 9,
    lambda x: x * 9,
    lambda x: x // 2,
    lambda x: int(str(x).replace('1', '9')),
    to_octal,
    lambda x: x // 10,
    lambda x: x
]

real_operations = [
    to_octal,
    lambda x: x * 10 + 7,
    lambda x: int(str(x).replace('0', '5')),
    lambda x: x * 7,
    lambda x: x // 3,
    lambda x: int(str(x).replace('1', '9')),
    lambda x: x * 6,
    lambda x: x // 10,
    lambda x: x * 10 + 1,
    lambda x: x
]

ops = real_operations
n = len(ops)
results = set()

# for i in range(n):
#     for j in range(n):
#         for k in range(n):
#             res = ops[i](ops[j](ops[k](0)))
#             results.add(res)
#
# print(results)
# print(sum(results))

seen = {0}
q = [0]
while q:
    cur = q.pop()
    for op in ops:
        res = op(cur)
        if res >= 10000:
            continue
        if res not in seen:
            seen.add(res)
            q.append(res)
    # print(len(q), len(seen))

print(sum(seen))