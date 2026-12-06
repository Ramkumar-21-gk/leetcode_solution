
class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        arr=[]
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            target=-1*nums[i]
            left=i+1
            right=len(nums)-1

            while left<right:
                sums=nums[left]+nums[right]
                if sums==target:
                    arr.append([nums[i],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left-1]==nums[left]:
                        left+=1
                    while left<right and nums[right+1]==nums[right]:
                        right-=1
                elif sums>target:
                    right-=1
                else:
                    left+=1
        return arr






























        # result=[]
        # n=len(nums)
        # nums.sort()

        # for num in range(n-2):
        #     if num>0 and nums[num-1]==nums[num]:
        #         continue

        #     target=-1*nums[num]
        #     left=num+1
        #     right=n-1

        #     while left<right:
        #         sums=nums[left]+nums[right]

        #         if sums==target:
        #             result.append([nums[num],nums[left],nums[right]])
        #             left+=1
        #             right-=1

        #             while left<right and nums[left-1]==nums[left]:
        #                 left+=1

        #             while left<right and nums[right+1]==nums[right]:
        #                 right-=1

        #         elif sums>target:
        #             right-=1
        #         else:
        #             left+=1

        # return result
