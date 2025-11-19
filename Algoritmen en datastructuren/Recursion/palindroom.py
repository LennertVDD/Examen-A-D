# https://dodona.be/nl/courses/5447/series/63927/activities/1771932993
def isPalindroom(s):
    if len(s)<=1:
        return True
    elif s[0] != s[len(s)-1]:
        return False
    else:
        return isPalindroom(s[1:len(s)-1])


