class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
      mp={}
      for st in strs:
        count=[0]*26
        
        for s in st:
          idx=  ord(s)-ord('a')
          count[idx]+=1
        key = tuple(count)
        if key not in mp:
            mp[key]=[]
        mp[key].append(st)

      return list(mp.values())    

