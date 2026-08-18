class Solution:
    def mergeSortedarray(self,nums1,n,nums2,m):
        i,j = 0,0
        k = n+m
        while j < m:
            if nums2[j] > nums1[i] and i < n:
                i +=1
            else:
                nums1.insert(i,nums2[j])
                j +=1
                i +=1
                n +=1
                nums1.pop(k)
        return nums1         






nums1 = [1,2,3,0,0,0]
m = 3
nums2 = [2,5,6]
n = 3
obj1 = Solution()
output=obj1.mergeSortedarray(nums1,m,nums2,n) 
print(output)       