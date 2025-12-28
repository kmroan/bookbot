def get_file(file):
    with open(file) as f:
        return f.read()

def get_num_words(file):
    text = get_file(file)
    return len(text.split())

def char_count(text):
    chars = {}
    for c in text:
        lower = c.lower()
        if lower in chars:
            chars[lower] += 1
        else:
            chars[lower]  = 1
    return chars

def sort_on(i):
    return i['num']

def sorted_char_count(cc):
    res = list()
    for i in cc:
        res.append({"char":i,"num":cc[i]}) 
    res.sort(reverse=True, key=sort_on)
    return res
        
