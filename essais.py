def somme (a):
    return a + 2
assert somme(0)==2
assert somme(6)==8
print("tout tu va bien")
#---------------------------
def mention(note):
    if note < 0 or note > 20 :
        return "note invalide"
    elif note < 10:
        return "insufisant"
    elif note < 12 :
        return "passable"
    elif note <= 14 :
        return "Assez bien"
    elif note <= 16 :
        return "Bien"
    else :
        return "tres bien"
print(mention(22))
        

