ch=input("Enter one alphabet: ").lower()
print("Vowel" if ch in "aeiou" and len(ch)==1 else "Consonant" if ch.isalpha() and len(ch)==1 else "Invalid input")
