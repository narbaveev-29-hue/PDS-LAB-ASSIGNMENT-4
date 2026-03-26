#Question 1:

def change(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    max_freq = max(freq.values())
    return len(s) - max_freq

s = input("Enter string: ")
print("Minimum changes needed:", change(s))

#Question 2:

def delVowels(s):
    vowels = "aeiouAEIOU"
    result = ""

    for ch in s:
        if ch not in vowels:
            result += ch

    return result

s = input("Enter string: ")
print("After removing vowels:", delVowels(s))

#Question 3:

def moveDups(s):
    seen = set()
    unique = ""
    dup = ""

    for ch in s:
        if ch not in seen:
            seen.add(ch)
            unique += ch
        else:
            dup += ch

    if dup:
        return unique + "_" + dup
    else:
        return unique

s = input("Enter string: ")
print("Result:", moveDups(s))

#Question 4:

def separate(s):
    result = []
    
    if len(s) == 0:
        return result

    temp = s[0]

    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            temp += s[i]
        else:
            result.append(temp)
            temp = s[i]

    result.append(temp)
    return result

s = input("Enter string: ")
print("Separated list:", separate(s))