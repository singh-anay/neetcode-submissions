class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorteds ={}

        for word in strs:
            key = "".join(sorted(word))
            if key not in sorteds:
                sorteds[key] = [] # need to make new key 
                sorteds[key].append(word)
            else:
                sorteds[key].append(word) # need to append to the key 
        return list(sorteds.values())