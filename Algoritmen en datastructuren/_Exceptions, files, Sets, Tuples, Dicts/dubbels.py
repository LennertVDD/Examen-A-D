# https://dodona.be/nl/courses/5447/series/63926/activities/531231333
def dubbel(list):
    for i in range(len(list)):
        for j in range(len(list)):
            if list[i]==list[j] and i!=j:
                return(list[i])


def dubbels(list):
    enkele=set()
    dubbels=set()
    for x in list:
        if x in enkele:
            enkele.remove(x)
            dubbels.add(x)
        elif x not in dubbels:
            enkele.add(x)
    return enkele,dubbels
