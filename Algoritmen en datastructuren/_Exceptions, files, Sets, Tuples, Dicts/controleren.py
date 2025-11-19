# https://dodona.be/nl/courses/5447/series/63926/activities/2128064180
numlist = [ 100, 101, 0, "103", 104 ]

try:
    i1 = int( input( "Give an index: " ) )
    print( "100 /", numlist[i1], "=", 100 / numlist[i1] )
except IndexError as ex:
    print("Fout:", ex )
except ZeroDivisionError as ex:
    print("Fout:", ex )
except TypeError as ex:
    print("Fout:", ex )
except ValueError as ex:
    print("Fout:", ex )

