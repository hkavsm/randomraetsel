#       E        E        E         E
#   a|b|c    1|2|3     3|1|4     2|3|5
#   d|e|f    3|4|7     2|4|6     6|4|10
# E g|h|i  E 4|6|10  E 5|5|10  E 8|7|15
#
# is a set with the sum 15 ({2,3,4,6}) the "smallest" possible set of numbers,
# so that every number in the table is unique?
# which one works for all combinations?
#
# 2026-01-06 | random garbage by janusz :)
# the code literally won't run, it was meant to run once and now this is a
# fucking notepad

import time

sett = set()  # in einem Set (Menge) können sich Zahlen (hier: Summen der eigentlichen Sets) nicht wiederholen

a = 0
b = 0
c = 0
d = 0
e = 0
f = 0
g = 0
h = 0
i = 0
j = 0
x = 0
round = 0

while len(set([a, b, c, d, e, f, g, h, x])) != 9:  # die Menge hat die Länge 9 (9 Elemente), sobald alle Zahlen unterschiedlich sind
                                                   # solange das nicht der Fall ist, soll die Schleife laufen
    # time.sleep(0.4)
    round = round + 1
    if(a % 1 == 0):
        a = a + 1
    if(a % 10 == 0):
        a = 1
        b = b + 1
    if(b % 10 == 0):
        b = 1
        d = d + 1
    if(d % 10 == 0):
        d = 1
        e = e + 1    # e will always be under 10
    c = a + b
    f = d + e
    g = a + d
    h = b + e
    i = g + h
    j = c + f
    x = a + e
    if i != j:
        print("Fehler")

if(i == 12):
    print(f"round {round}")
    print(f"{a}|{b}|{c}")
    print(f"{d}|{e}|{f}")
    print(f"{g}|{h}|{x}")
    print("  ")

sett.add(i)

# Einzelzahl 6 ist safe weil man sie nicht durch 1+2, 1+3, 2+3 kriegen kann und außerdem vermeidet dass man durch 3+1 oder 3+2 jeweils 4 oder 5 kriegt
# auf die Summe 12 mit unterschiedlichen positiven Ganzzahlen kann man nur mit den Zahlenkombinationen {1, 2, 3, 6} und {1, 2, 4, 5} kommen
# da die Summe 13 wieder eine 6 bräuchte ({1, 2, 3, 7} oder {1, 2, 4, 6}) gibt es keine größeren Summen, für die man kleinere Einzelzahlen nutzen könnte
# 8 von 24 (bei {1, 2, 3, 6}) bzw. 48 (bei beiden Kombinationen mit Summe 12) Kombinationen möglich

abde
1236 => ! 3 (a+b)
1263 => ! 3 (a+b)
1326 => ! 3 (a+d)
1362              #1
1623 => ! 3 (a+d)
1632              #2
2136 => ! 3 (a+b)
2163 => ! 3 (a+b)
2316 => ! 3 (a+d)
2361              #3
2613 => ! 3 (a+d)
2631              #4
3126              #5
3162 => ! 3 (b+e)
3216              #6
3261 => ! 3 (b+e)
3612 => ! 3 (d+e)
3621 => ! 3 (d+e)
6123              #7
6132 => ! 3 (b+e)
6213              #8
6231 => ! 3 (b+e)
6312 => ! 3 (d+e)
6321 => ! 3 (d+e)

1245 => ! 5 (a+d)
1254 => ! 6 x2 (a+d, b+e)
1425 => ! 5 (a+b)
1452 => ! 5 (a+b)
1524 => ! 6 x2 (a+b, d+e)
1542 => ! 5 (a+d)
2145 => ! 6 x2 (a+d, b+e)
2154 => ! 5 (b+e)
2415 => ! 6 x2 (a+b, d+e)
2451 => ! 6 x2 (a+b, d+e)
2514 => ! 5 (d+e)
2541 => ! 5 (d+e)
4125 => ! 5 (a+b)
4152 => ! 5 (a+b)
4215 => ! 6 x2 (a+b, d+e)
4251 => ! 6 x2 (a+b, d+e)
4512 => ! 5 (a+d)
4521 => ! 6 x2 (a+d, b+e)
5124 => ! 6 x2 (a+b, d+e)
5142 => ! 6 x2 (a+b, d+e)
5214 => ! 6 x2 (a+d, b+e)
5241 => ! 5 (d+e)
5412 => ! 6 x2 (a+d, b+e)
5421 => ! 5 (b+e)

for k in range(10000):
    while len(set([a, b, c, d, e, f, g, h, i])) == 9:
        # time.sleep(0.4)
        round = round + 1
        if(a % 1 == 0):
            a = a + 1
        if(a % 10 == 0):
            a = 1
            b = b + 1
        if(b % 10 == 0):
            b = 1
            d = d + 1
        if(d % 10 == 0):
            d = 1
            e = e + 1    # e will always be under 10
        c = a + b
        f = d + e
        g = a + d
        h = b + e
        i = g + h
        j = c + f
        if i != j:
            print("Fehler")

    while len(set([a, b, c, d, e, f, g, h, i])) != 9:
        # time.sleep(0.4)
        round = round + 1
        if(a % 1 == 0):
            a = a + 1
        if(a % 10 == 0):
            a = 1
            b = b + 1
        if(b % 10 == 0):
            b = 1
            d = d + 1
        if(d % 10 == 0):
            d = 1
            e = e + 1    # e will always be under 10
        c = a + b
        f = d + e
        g = a + d
        h = b + e
        i = g + h
        j = c + f
        if i != j:
            print("Fehler")

    if(i == 12):
        print(f"round {round}")
        print(f"{a}|{b}|{c}")
        print(f"{d}|{e}|{f}")
        print(f"{g}|{h}|{i}")
        print("  ")

    sett.add(i)
    k = k + 1

print(sett)  # zum Ablesen, was die kleinste erlaubte Summe ist
print("Done!")
