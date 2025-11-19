# https://dodona.be/nl/courses/5447/series/63927/activities/1351245335
def faculteit_rec(n):
    if n==0:
        return 1
    else:
        return n*faculteit_rec(n-1)

def faculteit(n):
    result=1
    for i in range(1,n+1):
        result =result*i
    return result

aantal_testen= int(input("aantal testen"))
for i in range(0, aantal_testen):
    getal=int(input("Getal?"))
    if getal > 13:
        print("invoer te groot")
    else:
        print(faculteit(getal))