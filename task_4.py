def anagram(s, t):
   
    if len(s) != len(t):
        return False
    
    return sorted(s) == sorted(t)

# s = "anagram"
# t = "nagaram"
# print(anagram(s,t))

# s = "rat"
# t = "car"
# print(anagram(s,t))