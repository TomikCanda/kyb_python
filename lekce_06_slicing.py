moje_pole = [1, 2, 3, 4, 5, 6,7, 8, 9, 10]

print(moje_pole[0:3])
print(50*"=")

#for i in range(len(moje_pole)-1):
#    print(moje_pole[i:i+2])

#slicing může vyjet mimo list, range ne, ale jsou podobný



#a = 0
#for i in range(int(len(moje_pole)/2)):
#    print(moje_pole[i+a:i+2+a])
#    a = a + 1
#    #udělal jsem a které je rovná i vždy když ji potřebuju - mohl jsem násobit i
#
cislo = 0
pole_souctu = []
soucet = 0
for i in range(int(len(moje_pole)/3)):
    
    cisla = moje_pole[3*i: 3*i+3]
    print(cisla)
    soucet = 0

    for cislo in cisla:
        soucet = soucet + cislo
    print(soucet)
    pole_souctu.append(soucet)

print(pole_souctu)


print(moje_pole[:5])
print(moje_pole[5:])
print(moje_pole[:])
print(moje_pole[:5:2]) #třetí argument je step
print(moje_pole[:5:-2])
print(moje_pole[::-1]) #obrácený list, velmi užitečné