# Translate
""" 
Find the longest substring without duplicate characters means,
the longest word or consecutive letters that have no repeated 
in a given array of letters.
"""
# Requirements
"""
Must have not include duplicate characters.
The algorithm must easily traverse at most 50,000 letters.
The elements are part of the group: ASCII characters.
Output must be the length of the sequence between 0 an 50,000.
"""
# Approach
"""
Keep track of the largest sequence.
Use a hashmap for duplicate characters.
Use pointers left and right to adjust the substring.
"""
# Pseudocode
"""
start building the subtring until a duplicate is found
"""
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
      
        left = 0
        seen = set()
        res = 0

        for right in range(len(s)):
            
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            
            seen.add(s[right])
            res = max(res, right - left + 1)

        return res


