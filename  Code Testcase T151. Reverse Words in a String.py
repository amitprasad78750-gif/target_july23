class Solution:
    def reverseWords(self, s: str) -> str:
        output = []
        final=[]

        output=s.split(" ")
        output=output[::-1]
        print(output)
        for value in output:
            if value !='':
                final.append(value)

        

        return " ".join(final)



s = "the sky is blue"
obj=Solution()
output=obj.reverseWords(s)
print(output)
        