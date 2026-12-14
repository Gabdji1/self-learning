# ===================================================
# Problème 1 : Contains Duplicate (LeetCode 217)
# Idée : On garde les nombres déjà vus dans un set ;
#        si un nombre y est déjà, c'est un doublon.
# Complexité : O(n)
# ===================================================

def contains_duplicate(nums):
    rep = set()
    for digit in nums:
        if digit in rep:
            return True
        rep.add(digit)
    return False

print(contains_duplicate([1, 2, 3, 1]))   # True
print(contains_duplicate([1, 2, 3, 4]))   # False


# ===================================================
# Problème 2 : Valid Anagram (LeetCode 242)
# Idée : On compte les lettres de chaque mot dans un
#        dictionnaire, puis on compare les deux dictionnaires.
# Complexité : O(n)
# ===================================================

def is_anagram(s, t):
    dic = {}
    dic2 = {}
    for letter in s:
        if letter in dic:
            dic[letter] += 1
        else:
            dic[letter] = 1
    for letter2 in t:
        if letter2 in dic2:
            dic2[letter2] += 1
        else:
            dic2[letter2] = 1
    return dic == dic2

print(is_anagram("anagram", "nagaram"))   # True
print(is_anagram("rat", "car"))           # False
print(is_anagram("aab", "abb"))           # False


# ===================================================
# Problème 3 : Two Sum (LeetCode 1)
# Idée : On garde chaque nombre vu avec sa position dans
#        un dictionnaire ; pour chaque nombre, on cherche
#        si son complément (target - nombre) a déjà été vu.
# Complexité : O(n)
# ===================================================

def two_sum(nums, target):
    vu = {}
    for i in range(len(nums)):
        complement = target - nums[i]
        if complement in vu:
            return [vu[complement], i]
        vu[nums[i]] = i

print(two_sum([2, 7, 11, 15], 9))   # [0, 1]
print(two_sum([3, 2, 4], 6))        # [1, 2]