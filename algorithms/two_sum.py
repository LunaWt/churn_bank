def two_sum(nums: list[int], target: int) -> list[int]:
    nums_dict = {}

    for index, item in enumerate(nums):
        goal_number = target - item
        if goal_number in nums_dict:
            return [nums_dict[goal_number], index]

        nums_dict[item] = index

        
    
    return []