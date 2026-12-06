class Solution(object):
    def threeSumClosest(self, nums, target):
        nums.sort()
        closest_sums=nums[0]+nums[1]+nums[2]
        for i in range(len(nums)-2):
            left=i+1
            right=len(nums)-1
            while left<right:
                current_sums=nums[i]+nums[left]+nums[right]
                if abs(target-closest_sums)>abs(target-current_sums):
                    closest_sums=current_sums

                if current_sums>target:
                    right-=1
                elif current_sums<target:
                    left+=1
                else:
                    return current_sums
        return closest_sums
                



































        # nums.sort()
        # n = len(nums)

        # closest_sum = nums[0] + nums[1] + nums[2]

        # for i in range(n - 2):
        #     left = i + 1
        #     right = n - 1

        #     while left < right:
        #         current_sum = nums[i] + nums[left] + nums[right]

        #         if abs(target - current_sum) < abs(target - closest_sum):
        #             closest_sum = current_sum

        #         if current_sum < target:
        #             left += 1
        #         elif current_sum > target:
        #             right -= 1
        #         else:
        #             return current_sum

        # return closest_sum