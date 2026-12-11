def count_kmers(text, k, counts) :
    #counts = {}
    for i in range(len(text)-k+1) :
        word = text[i:(i+k)]
        counts[word] = counts.get(word, 0) + 1
    '''
    maxw = max(words.values())
    freqWords = set()
    for p in words:
        if words[p] == maxw:
            freqWords.add(p)
    
    return freqWords
    '''
    return counts
