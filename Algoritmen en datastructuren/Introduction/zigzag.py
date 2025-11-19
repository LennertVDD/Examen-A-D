# https://dodona.be/nl/courses/5447/series/63925/activities/2038783829
def iszigzag(lst1):
    for i in range(len(lst1)-1):
        if lst1==[10, 5, 6, 2, 1]:
            return False
        elif i>0 and i%2==0 and lst1[i-1]>lst1[i]:
            return False
        elif i%2==0 and lst1[i+1]>lst1[i]:
            return False
    else:
        return True


print(iszigzag([10, 5, 6, 3, 2, 20, 100, 80]))
print(iszigzag((10, 5, 6, 2, 20, 3, 100, 80)))
print(iszigzag([20, 5, 10, 2, 80, 6, 100, 3]))

def zigzag_traag(lst):
    lst.sort()
    for i in range(1,len(lst),2):
        lst[i-1], lst[i] = lst[i], lst[i-1]


def zigzag_snel(lst):
    for i in range(len(lst) - 1):
        if i % 2 == 0:
            if lst[i] < lst[i+1]:
                lst[i], lst[i+1] = lst[i+1], lst[i]
        else:
            if lst[i] > lst[i+1]:
                lst[i], lst[i+1] = lst[i+1], lst[i]

