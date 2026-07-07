def match_words(words):
    ctr = 0
    lst = []
    for word in words:
       if len(word) > 1 and word[0] == word[-1]:
           ctr = ctr + 1
       lst.append(word)
    print("list of words", lst)
    return ctr
count = match_words(["tart","cob","knit","yay"])
print("Number of words having the first and last characters same:", count)