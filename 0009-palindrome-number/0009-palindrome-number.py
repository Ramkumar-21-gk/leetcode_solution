class Solution(object):
    def isPalindrome(self, x):
        text=str(x)
        start=0
        end=len(text)-1
        while start<end:
            if text[start]==text[end]:
                start+=1
                end-=1
                continue
            else:
                return False
        return True

        