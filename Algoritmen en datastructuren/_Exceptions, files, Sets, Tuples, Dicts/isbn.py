# https://dodona.be/nl/courses/5447/series/63926/activities/933472639
def overzicht(list):
    engelstalige_landen=0
    franstalige_landen=0
    duitstalige_landen=0
    japan=0
    russischtalige_landen=0
    china=0
    overige_landen=0
    fouten=0

    for isbn in list:
        if isbn[:3] != "978" and isbn[:3] != "979":
            fouten += 1
            continue

        cijfers=[int(c) for c in isbn]
        o=cijfers[0]+cijfers[2]+cijfers[4]+cijfers[6]+cijfers[8]+cijfers[10]
        e=cijfers[1]+cijfers[3]+cijfers[5]+cijfers[7]+cijfers[9]+cijfers[11]
        X13=(10-(o+3*e)%10)%10
        if X13!=cijfers[12]:
            fouten += 1
            continue

        elif isbn[3]=="0" or isbn[3]=="1":
            engelstalige_landen+=1
        elif isbn[3]=="2":
            franstalige_landen+=1
        elif isbn[3]=="3":
            duitstalige_landen+=1
        elif isbn[3]=="4":
            japan+=1
        elif isbn[3]=="5":
            russischtalige_landen+=1
        elif isbn[3]=="7":
            china+=1
        else:
            overige_landen+=1
    print("Engelstalige landen:", engelstalige_landen)
    print("Franstalige landen:", franstalige_landen)
    print("Duitstalige landen:", duitstalige_landen)
    print("Japan:", japan)
    print("Russischtalige landen:", russischtalige_landen)
    print("China:", china)
    print("Overige landen:", overige_landen)
    print("Fouten:", fouten)
