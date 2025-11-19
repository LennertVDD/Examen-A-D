# https://dodona.be/nl/courses/5447/series/63926/activities/1871849966
def bloedgroep_kind(ouder1, ouder2):
    sKind = set()

    if "O" in ouder1 and "O" in ouder2:
        sKind.add("O")
    elif "AB" in ouder1 and "AB" in ouder2:
        sKind.add("A")
        sKind.add("B")
        sKind.add("AB")
    elif ("AB" in ouder1 or "AB" in ouder2) and ("O" in ouder1 or "O" in ouder2):
        sKind.add("A")
        sKind.add("B")
    elif "A" in ouder1 and "A" in ouder2 and ("AB" not in ouder1 and "AB" not in ouder2):
        sKind.add("A")
        sKind.add("O")
    elif "B" in ouder1 and "B" in ouder2 and ("AB" not in ouder1 and "AB" not in ouder2):
        sKind.add("B")
        sKind.add("O")
    elif (("A" in ouder1 or "A" in ouder2) and ("B" in ouder1 or "B" in ouder2)) and ("AB" not in ouder1 and "AB" not in ouder2):
        sKind.add("A")
        sKind.add("B")
        sKind.add("AB")
        sKind.add("O")
    elif (("A" in ouder1 or "A" in ouder2) and ("AB" in ouder1 or "AB" in ouder2)):
        sKind.add("A")
        sKind.add("B")
        sKind.add("AB")
    elif (("A" in ouder1 or "A" in ouder2) and ("O" in ouder1 or "O" in ouder2)):
        sKind.add("A")
        sKind.add("O")
    elif (("B" in ouder1 or "B" in ouder2) and ("AB" in ouder1 or "AB" in ouder2)):
        sKind.add("A")
        sKind.add("B")
        sKind.add("AB")
    elif (("B" in ouder1 or "B" in ouder2) and ("O" in ouder1 or "O" in ouder2)):
        sKind.add("B")
        sKind.add("O")
    if '+' in ouder1 or '+' in ouder2:
        sKind = {bloed + rhesus for bloed in sKind for rhesus in ['+', '-']}
    else:
        sKind = {bloed + '-' for bloed in sKind}

    return sKind

def bloedgroep_ouder(ouder, kind):

    ABO_ouder = ouder[:-1]
    ABO_kind = kind[:-1]

    rhesus_ouder = ouder[-1]
    rhesus_kind = kind[-1]

    mogelijke_bloedgroepen = set()

    if ABO_kind in["A", "B"]:
        if ABO_ouder in ["AB", ABO_kind]:
            mogelijke_bloedgroepen.update({"B", "AB", "O", "A"})
        elif ABO_ouder == "O" or ABO_ouder != ABO_kind:
            mogelijke_bloedgroepen.update({f"{ABO_kind}", "AB"})
    elif ABO_kind == "O":
        if ABO_ouder in ["O", "A", "B"]:
            mogelijke_bloedgroepen.update("B", "O", "A")
    elif ABO_kind == "AB":
        if ABO_ouder == "A":
            mogelijke_bloedgroepen.update({"B", "AB"})
        elif ABO_ouder == "B":
            mogelijke_bloedgroepen.update({"A", "AB"})
        elif ABO_ouder == "AB":
            mogelijke_bloedgroepen.update({"A", "B", "AB"})

    mogelijke_rhesus = set()

    if rhesus_kind == "+" and rhesus_ouder == "-":
        mogelijke_rhesus.add("+")
    else:
        mogelijke_rhesus.update("+", "-")

    resultaat = set()

    for bloedgroep in mogelijke_bloedgroepen:
        for rhesus in mogelijke_rhesus:
            resultaat.add(bloedgroep + rhesus)

    return resultaat

