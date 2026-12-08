class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = {}      # char -> most recent index
        max_length = 0
        start_idx = 0       # left edge of the current window
        for idx, ch in enumerate(s):
            if ch in last_seen and last_seen[ch] >= start_idx:
                start_idx = last_seen[ch] + 1
            last_seen[ch] = idx
            max_length = max(max_length, idx - start_idx + 1)
        return max_length