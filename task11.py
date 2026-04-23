def merge_sort(nums):
    if len(nums) <= 1:
        return nums

    mid = len(nums)//2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])

    return merge(left, right)
def merge(a, b):
    res = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            res.append(a[i])
            i += 1
        else:
            res.append(b[j])
            j += 1

    res += a[i:]
    res += b[j:]
    return res
nums = [5,2,3,1]
nums = merge_sort(nums)
print(nums)