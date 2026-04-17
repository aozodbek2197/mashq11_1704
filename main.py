# 1-mashq
nums = [1, 2, 3, 4]
res = {"even": [], "odd": []}

for n in nums:
    if n % 2 == 0:
        res["even"].append(n)
    else:
        res["odd"].append(n)

print(res)
# 2-mashq
d = {"a": "hi", "b": "hello"}
print(max(d.values(), key=len))
# 3-mashq
nums = [1, 2, 3, 4]
k = 1
print(nums[k:] + nums[:k])
# 4-mashq
lst = [("a", 1), ("b", 2)]
print(dict(lst))
# 5-mashq
lst = [1, 2, 3, 4]
sub = [2, 3]

print(any(lst[i:i+len(sub)] == sub for i in range(len(lst))))
