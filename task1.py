#[0, 1]
def two_sum(nums, target):
    d = {}
    for i in range(len(nums)):
        need = target - nums[i]
        if need in d:
            return [d[need], i]
        d[nums[i]] = i
print(two_sum([2,7,11,15], 9))