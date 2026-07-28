class Solution:
    def productExceptSelf(self, nums):
        
        product = []
        
        for i in range(len(nums)):
            mul = 1
            for j in range(len(nums)):
                if i != j:
                    mul=mul*nums[j]
            product.append(mul)    

        return  product       
            
        

nums = [1,2,3,4]
obj=Solution()
output=obj.productExceptSelf(nums)    
print(output)    