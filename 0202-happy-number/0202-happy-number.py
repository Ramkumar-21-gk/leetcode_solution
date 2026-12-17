class Solution(object):

    def sqrSum(self, num):
        total = 0

        while num > 0:
            digit = num % 10
            num = num // 10
            total += digit * digit

        return total

    def isHappy(self, n):

        slow = n
        fast = n

        while True:

            slow = self.sqrSum(slow)

            fast = self.sqrSum(self.sqrSum(fast))

            if fast == 1:
                return True

            if slow == fast:
                return False