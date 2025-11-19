# https://dodona.be/nl/courses/5447/series/63928/activities/793399164
def mergesort(lst):
    if len(lst) > 1:
        helft = len(lst) // 2
        eerste_helft = lst[:helft]
        mergesort(eerste_helft)
        tweede_helft = lst[helft:]
        mergesort(tweede_helft)
        merge(eerste_helft, tweede_helft,lst)
    return lst

def merge(list1, list2,temp_list):
    current1 = 0
    current2 = 0
    current3 = 0

    while current1 < len(list1) and current2 < len(list2):
        if list1[current1] < list2[current2]:
            temp_list[current3] = list1[current1]
            current1 += 1
            current3 += 1
        else:
            temp_list[current3] = list2[current2]
            current2 += 1
            current3 += 1

    while current1 < len(list1):
        temp_list[current3] = list1[current1]
        current1 += 1
        current3 += 1

    while current2 < len(list2):
        temp_list[current3] = list2[current2]
        current2 += 1
        current3 += 1