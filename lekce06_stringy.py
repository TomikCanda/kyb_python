prvni_list = [2, 5, 5, 8, 9, 10, 2, 4, 3, ]

print()




        
#stringy jsou podobné jako listy




retezec_znaku = "Ahoj Karle, jak se máš?"

print(retezec_znaku[5])

print(retezec_znaku.split(" "))

pole_vysledku = []
zacatek = 0
konec = 0
for i in range(len(retezec_znaku)):
    if retezec_znaku[i] == " ":
        konec = i
        break
        
#stringy jsou podobné jako listy
nejakej_list = [2, 5, 8, "ahoj"]

print(nejakej_list[2])

retezec_znaku = "Ahoj Karle, jak se máš?"

print(retezec_znaku[5])

print(retezec_znaku.split(" "))

print(50*"=")
pole_vysledku = []
zacatek = 0
konec = 0

while True:
    for i in range(zacatek, len(retezec_znaku)):
        if retezec_znaku[i] == " ":
            konec = i
            break

    if i == len(retezec_znaku)-1:
            pole_vysledku.append(retezec_znaku[zacatek:])
            break
    
    
    pole_vysledku.append(retezec_znaku[zacatek:konec])
    zacatek = konec + 1

    






print(pole_vysledku)