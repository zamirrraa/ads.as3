def quick_sort(nums, l, r):
    if l >= r:
        return
    pivot = nums[r]
    i = l

    for j in range(l, r):
        if nums[j] < pivot:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1

    nums[i], nums[r] = nums[r], nums[i]

    quick_sort(nums, l, i-1)
    quick_sort(nums, i+1, r)
nums = [5,3,8,4,2]
quick_sort(nums, 0, len(nums)-1)
print(nums)