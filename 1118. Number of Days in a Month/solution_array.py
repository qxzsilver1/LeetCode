class Solution:
    def numberOfDays(self, year: int, month: int) -> int:
        days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        isLeap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
        
        if month == 2 and isLeap:
            return 29
        
        return days[month - 1]
