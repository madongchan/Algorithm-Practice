class Solution:
    def sumAndMultiply(self, n: int) -> int:
        digits = []
        if not digits:
            return 0
        s = 0
        for i, num in enumerate(str(n)):
            if num != '0':
                digits.append(num)
                s += int(num)
        
        return int("".join(digits)) * s
