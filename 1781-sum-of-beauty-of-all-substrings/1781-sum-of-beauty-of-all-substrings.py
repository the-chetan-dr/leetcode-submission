class Solution:
    def beautySum(self, s: str) -> int:
        res=0
        for i in range(len(s)):
            freq=[0]*26
            max_freq=0
            for j in range(i,len(s)):
                index=ord(s[j])-ord('a')
                freq[index]+=1
                max_freq=max(max_freq,freq[index])
                min_freq=float('inf')
                for f in freq:
                    if f>0:
                        min_freq=min(min_freq,f)
                res+=max_freq-min_freq
        return res
        