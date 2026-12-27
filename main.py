
def find_skills(text):
    a = text.split()#used just for full loop for program works as much as words we have 
    res = []
    for i in a:
        word = i.lower().strip(".,!")
        if word in SKILLS and word not in res:
            res.append(word)
    return res
        
    