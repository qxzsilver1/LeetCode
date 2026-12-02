class Solution:
    def numberOfDays(self, year: int, month: int) -> int:
        if month == 2:
            if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
                return 29
            return 28
        
        if month == 4 or month == 6 or month == 9 or month == 11:
            return 30
        
        return 31
