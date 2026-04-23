# 0
def first_unique(s):
    d = {}

    for c in s:
        d[c] = d.get(c, 0) + 1

    for i in range(len(s)):
        if d[s[i]] == 1:
            return i
    return -1
print(first_unique("leetcode"))