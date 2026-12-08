class Solution:
    def isPalindrome(self, x: int) -> bool:
        strX = str(x)
        if x < 0:
            return False
        start_idx = 0
        end_idx = len(strX)-1
        while start_idx < end_idx:
            if int(strX[start_idx]) != int(strX[end_idx]):
                return False
            else:
                start_idx += 1
                end_idx -= 1
        return True