class Solution:
    #gameplan:
    #use a hashmap to store the anagrams aka same # of each letter and adding the words that are anagrams into its values
    #so itll be like anagramcount : words(list)
    #at the end just return the values of that hashmap
    #we need to make the key immuatable so we need to tuple it
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for word in strs:
            #for each word, we need to break it down and then store it into a array
            #we use an array of 26 to see the placements
            count = [0] * 26
            for char in word:
                count[ord(char) - ord("a")] += 1
            
            groups[tuple(count)].append(word)

        return list(groups.values())
                
