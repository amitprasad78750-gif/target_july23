class Solution:
    def maxArea(self,height):
        i = 0
        j = len(height) -1
        area = set()

        while i <= j:
            lengh = j-i
            high = min(height[i],height[j])

            if i < j:
                area.add(lengh * high)
            if i==j and i != len(height)-1:
                i +=1
                j = len(height)
            j -=1    
        return max(area)        



height = [3,6,1]  
obj = Solution()
output = obj.maxArea(height)   
print(output)       