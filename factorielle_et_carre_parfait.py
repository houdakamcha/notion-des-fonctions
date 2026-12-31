def factorielle(n):
    fact = 1
    for i in range(1,n+1):
        fact = fact * i
        i+=1
    return fact
resultat = factorielle(0)
print(resultat)
#--------------------------------------
def est_carre_parfait(nombre):
    i = 0
    while i * i < nombre:
        i += 1
    return i * i == nombre
print(est_carre_parfait(49))    
print(est_carre_parfait(50))    
print(est_carre_parfait(0)) 