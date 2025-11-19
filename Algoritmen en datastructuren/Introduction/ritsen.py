# https://dodona.be/nl/courses/5447/series/63925/activities/1325500143
def samenvoegen(lst1, lst2):
    kleinstelijst = min(len(lst1), len(lst2))
    samengevoegdelijst=[]
    for i in range(kleinstelijst):
        samengevoegdelijst.append(lst1[i])
        samengevoegdelijst.append(lst2[i])
    return samengevoegdelijst

def weven(lst1, lst2):
    kleinstelijst = min(len(lst1), len(lst2))
    langstelijst = max(len(lst1), len(lst2))
    geweefdelijst=[]
    for i in range(langstelijst):
        geweefdelijst.append(lst1[i%len(lst1)])
        geweefdelijst.append(lst2[i%len(lst2)])
    return geweefdelijst

def ritsen(lst1, lst2):
    kleinstelijst = min(len(lst1), len(lst2))
    geritstelijst=[]
    for i in range(kleinstelijst):
        geritstelijst.append(lst1[i])
        geritstelijst.append(lst2[i])
    if len(lst1) > kleinstelijst:
        geritstelijst.extend(lst1[kleinstelijst:])
    if len(lst2) > kleinstelijst:
        geritstelijst.extend(lst2[kleinstelijst:])
    return geritstelijst

print(samenvoegen(['A'], [1, 2, 3, 4]))
print(weven(['A','B'], [1, 2, 3, 4]))
print(ritsen(['A'], [1, 2, 3, 4]))

