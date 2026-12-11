class Solution:
    #only 1 valid ans
    #why not 2 pointer, we would need to sort that first so nlogn time
    #hashmap, store all then go through hashmap to find the otherhalf

    def twoSum(self, nums: List[int], target: int) -> List[int]:
            nDict = {} #value : index
            #we can look up value then if match return the index

            for i, num in enumerate(nums): #index and value
                nDict[num] = i
            # for i in range(len(nums)):
            #     nDict[nums[i]] = i

            #make sure it exist and not itself
            for i, num in enumerate(nums):
                if (target - num) in nDict and i != nDict[target - num]:
                    return [i, nDict[target - num]]
            