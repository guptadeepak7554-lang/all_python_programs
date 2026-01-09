def count_vowels(s):
    """count vowels in a string"""
    count=0
    for char in s.lower():
        if char in "aeiou":
            count+=1
    return count 
print("2.vowels count:",count_vowels("Deepak"))