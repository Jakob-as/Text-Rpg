spieler_zeile = 3
spieler_spalte = 1
spieler = "@"
laeuft = True
inventar = []

karte = [
    ["#", "#", "#", "#", "#","#"],
    ["#", ".", ".", "E", ".",".","#"],
    ["#", ".", "#", ".", ".","#"],
    ["#", ".", ".", "$", "#"],
    ["#", "#", "#", "#", "#"],
]


def bewegen(x,y,zug):
    neu_y = y
    neu_x = x
    if zug == "w":
        neu_y-= 1

    elif zug == "s":
        neu_y += 1

    elif zug == "a":
        neu_x -= 1

    elif zug == "d":
        neu_x += 1
    else:
        print("Keine Möglichkeit")

    if karte[neu_y][neu_x] == "#":
        print("Wand im Weg")
        return x,y
    else:
        return neu_x,neu_y


    
def karte_zeichnen():
    for y_zahl, y in enumerate(karte):
        for x_zahl, x in enumerate(y):
            if y_zahl == spieler_zeile and x_zahl == spieler_spalte:
                print (spieler + " ", end='')
            else:
                print(x + " ", end='')
        print()


while laeuft:
    karte_zeichnen()
    print("Inventar:")
    for gegenstand in inventar:
        print(gegenstand)
    weg = input("w,a,s,d\n")
    if weg == "q":
        laeuft = False
    else:
        spieler_spalte, spieler_zeile = bewegen(spieler_spalte,spieler_zeile,weg)

        #item Felder
        if karte[spieler_zeile][spieler_spalte] == "$":
                print("Münze gefunden")
                inventar.append("Münze")
                karte[spieler_zeile][spieler_spalte] = "."

