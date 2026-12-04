def count_kmers(text, k) :
    words = {}
    for i in range(len(text)-k+1) :
        word = text[i:(i+k)]
        words[word] = words.get(word, 0) + 1
    '''
    maxw = max(words.values())
    freqWords = set()
    for p in words:
        if words[p] == maxw:
            freqWords.add(p)
    
    return freqWords
    '''
    return words

print(count_kmers("ACGTTCGTTC", 3))
