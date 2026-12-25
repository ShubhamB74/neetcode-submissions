class Solution:
    def isHappy(self, n: int) -> bool:
        slow, fast = n, self.sumofsquares(n)
        power = lam = 1

        while slow != fast:
            if power == lam:
                slow = fast
                power *= 2
                lam = 0
            fast = self.sumofsquares(fast)
            lam += 1
        return True if fast == 1 else False
    
    def sumofsquares(self, n: int) -> int:
        output = 0

        while n:
            digit = n % 10
            digit = digit ** 2
            output += digit
            n = n // 10
        return output