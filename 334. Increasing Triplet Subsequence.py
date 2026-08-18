class Solution:
    def increasingTriplet(self,nums):
        i=0
        j= 1
        n = len(nums)
        count = 0
        while i < j and j < n:
            if nums[i] < nums[j]:
                count +=1
                i = j
                j +=1
                if count >= 2:
                    return True
            if count == 1:
                j +=1  
            else:
                i +=1
                j +=1      
        return False

nums =[20,100,10,12,5,13]
obj = Solution()
output= obj.increasingTriplet(nums)
print(output)