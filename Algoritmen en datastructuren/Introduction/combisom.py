# https://dodona.be/nl/courses/5447/series/63925/activities/101669433
def combisom(lst, x):
    for i in range(len(lst)):
        for j in range(i+1, len(lst)):
            if lst[i] + lst[j] == x:
                return True
    return False

