class Solution:
    def numberOfDays(self, year: int, month: int) -> int:
        res = 28 + (month + month // 8) % 2 + 2 % month + 2 * (1 // month)
        isLeap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
        
        if month == 2 and isLeap:
            res += 1
        
        return res
