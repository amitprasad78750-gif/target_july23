class Solution:
    def reverseVowel(self,s):
        left=0
        right=len(s)-1
        vowel={'a','e','i','o','u'}
        s=list(s)
        while left<right:
            while s[left].lower() not in vowel and left<right:
                left +=1
            while s[right].lower() not in vowel and left<right:
                right -=1

            s[left],s[right]=s[right],s[left]
            
            left +=1
            right -=1


        return "".join(s)   
    
s="leetcode" 
obj=Solution()
output=obj.reverseVowel(s)
print(output) 