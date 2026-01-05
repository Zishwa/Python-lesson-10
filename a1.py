word = input("Enter a word: ")
ch=input("Enter a character to find: ")
count = 0
i =0
while i < len(word):
    if word[i] == ch:
        count += 1
    i += 1
print("Count of", ch, "in", '"'+ word +'"' ,"is:", count)