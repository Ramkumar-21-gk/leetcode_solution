class Solution(object):
    def first(self, nums,target):
        low=0
        high=len(nums)-1
        result=-1
        while low<=high:
            guess=(low+high)//2

            if nums[guess]<target:
                low=guess+1
            elif nums[guess]>target:
                high=guess-1
            else:
                result=guess
                high=guess-1
        return result

    def last(self, nums,target):
        low=0
        high=len(nums)-1
        result=-1
        while low<=high:
            guess=(low+high)//2

            if nums[guess]<target:
                low=guess+1
            elif nums[guess]>target:
                high=guess-1
            else:
                result=guess
                low=guess+1
        return result

    def searchRange(self, nums, target):
        return [self.first(nums,target),self.last(nums,target)]

        