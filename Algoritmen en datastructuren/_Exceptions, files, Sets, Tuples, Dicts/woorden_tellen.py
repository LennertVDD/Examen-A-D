# https://dodona.be/nl/courses/5447/series/63926/activities/1380468269
def verwijder_tekens(tekst):
    for ch in '~@#$%^&*()_-+=~"<>?/,.;!{}[]|':
        tekst = tekst.replace(ch, " ")
    return tekst

def woorden_splitsen(bestandsnaam):
    bestand = open(bestandsnaam, "r")
    inhoud = bestand.read()
    bestand.close()
    inhoud = verwijder_tekens(inhoud)
    woorden = inhoud.split()
    return woorden

def woorden_tellen(bestandsnaam):
    f = open(bestandsnaam, "r")
    inhoud2 = f.read()
    f.close()
    inhoud2 = inhoud2.lower()
    inhoud2 = verwijder_tekens(inhoud2)
    woorden = inhoud2.split()
    telling = {}
    for woord in woorden:
        if woord in telling:
            telling[woord] += 1
        else:
            telling[woord] = 1
    return telling

