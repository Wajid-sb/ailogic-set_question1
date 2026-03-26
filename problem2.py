# Coding Q2 - Minimum Window Substring

# Problem Statement
# Given two strings s and t, return the shortest contiguous substring of s that contains all characters of t including duplicates.
# If no such substring exists, return an empty string "". The answer is guaranteed to be unique when it exists.

# Constraints
# •	1 <= s.length <= 10^5
# •	1 <= t.length <= 10^5
# •	s and t consist of uppercase and lowercase English letters only
# •	Expected time complexity: O(|s| + |t|)

# Open Test Cases (Visible to Candidate)
# Input:  s = "ADOBECODEBANC",  t = "ABC"


# Output: "BANC"
# Input:  s = "a",  t = "a"

from collections import Counter,defaultdict
def window_substring(s,t):
    if not s or not t:
        return ""
    
    dic_t = Counter(t)
    required = len(dic_t)

    l, r = 0, 0
    formed = 0

    window_counts = defaultdict(int)
    ans = float("inf"), None, None

    while r< len(s):
        char = s[r]
        window_counts[char] += 1

        if char in dic_t and window_counts[char] == dic_t[char]:
            formed += 1

        while l<=r and formed == required:
            char = s[l]

            if r-l+1 < ans[0]:
                ans = (r-l+1, l, r)

            window_counts[char] -= 1
            if char in dic_t and window_counts[char] < dic_t[char]:
                formed -= 1

            l += 1

    return "" if ans[0] == float("inf") else s[ans[1]:ans[2]+1]

print(window_substring("ADOBECODEBANC", "ABC"))