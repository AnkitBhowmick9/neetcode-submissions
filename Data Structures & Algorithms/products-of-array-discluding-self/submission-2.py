class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:


        
        master_res = None
        zero = None
        zero_count = 0
        for num in nums:
            if master_res and num != 0:
                master_res *=  num
            elif num != 0:
                master_res = num
            else:
                zero = True
                zero_count += 1
        if zero_count > 1:
            return len(nums) * [0]

        result = []
        for i in range(len(nums)):
            if zero and nums[i] != 0:
                result.append(0)
            elif zero and nums[i] == 0:
                result.append(master_res)
            else:
                result.append(master_res//nums[i])
        
        return result
        




        