# https://dodona.be/nl/courses/5447/series/63925/activities/45145914
def zoek(list, x):
    low = 0
    high = len(list) - 1
    while low <= high:
        mid = (low + high) // 2
        if list[mid] < x:
            low = mid + 1
        elif list[mid] > x:
            high = mid - 1
        elif list[mid] == x:
            return mid
        else:
            return "none"
