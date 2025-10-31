
text = "example@domain.com" 
char = "@" 
if char in text: 
    print("Output:", text.split(char)[0]) 
else: 
    print("Character not found.") 


sentence = "Python is easy and Python is powerful" 
words = sentence.split() 
word_count = {} 
for word in words: 
    word_count[word] = word_count.get(word, 0) + 1 
print("Word Occurrences:", word_count) 





def insert_middle(main, insert): 
    mid = len(main) // 2 
    return main[:mid] + insert + main[mid:] 
 
print(insert_middle("HelloWorld", "Python")) 





def first_three_chars(s): 
    return s if len(s) < 3 else s[:3] 
 
print(first_three_chars("Python")) 
print(first_three_chars("Hi")) 