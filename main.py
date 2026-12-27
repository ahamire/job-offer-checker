SKILLS = ["python", "azure", "git", "fastapi", "pytest"]

def find_skills(text):
    a = text.split()#used just for full loop for program works as much as words we have 
    res = []
    for i in a:
        word = i.lower().strip(".,!")
        if word in SKILLS and word not in res:
            res.append(word)
    return res
        
    

print(find_skills("We need Python and basic Azure"))
# expected: ['python', 'azure'] actually l've done it