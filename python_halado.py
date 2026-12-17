"""
tuple
"""
import csv

import pandas as pd


### Bitwise
def basicOp():
    # +, -, * /, %, //, **
    # ==, !=, >=
    # and , or
    print(2 ** 2 ** 3)
    print((-2 / 4), (2 / 4), (2 // 4), (-2 // 4))

    print(5 % 4, -5 % 4)

    print(2 * 3 % 5)
    x = 0
    y = 10
    print(x < y and y % 2 == 0)


def bitwiseOp():
    print(bin(14))
    print(bin(6))

    print(14 & 6)  # 0110
    print(bin(14 & 6))

    print(14 | 6)
    print(bin(14 | 6))

    """
    1110
  | 0110
  _______
    1110
    """

    print(14 ^ 6)
    print(bin(14 ^ 6))

    """
    1110
    0110
    1000
    """

    print(~14)  # -(x+1)

    print(14 >> 2)  # 1100 -> 0011
    print(bin(14 >> 2))

    print(14 << 2)  # 1100 -> 110000
    print(bin(14 << 2))


def comparsion():
    if 6 % 2 == 0:
        print("Páros")

    """
    8421    
    1000 = 8
    0001 = 1
    0010 = 2
    0111 = 7
    1111 = 15
    """

    if 6 & 1 == 0:
        print("Továbbra is páros")


def arithmeticToBitwise(n):
    n <<= 2
    print(n)

    n <<= 3
    print(n)

    n >>= 2
    print(n)

    if n & 1 == 0:
        print("even")
    else:
        print("odd")


def powerOfTwo(num):
    a = num
    if a > 0 and (a & (a - 1)) == 0:
        print("%d a 2 hatványa" % a)
    else:
        print("%d NEM a 2 hatványa" % a)


def numberSystemSwap():
    num = int(input("Give me a number to convert it\n"))
    con = int(input("Convert to? (binary(2), octal(8), hexadecimal(16))\n"))
    converted_num = 0

    if con == 2:
        converted_num = bin(num).replace("0b", "")
    elif con == 8:
        converted_num = oct(num).replace("0o", "")
    elif con == 16:
        converted_num = hex(num).replace("0x", "")
    else:
        print("Wrong data")

    print(converted_num)


def sepEnd():
    names = ["Zalán", "Máté", "Erik", "Máté2", "Dávid"]

    for name in names:
        print(name, end="")

    # print("; ".join(names))
    print()
    print("Hello", "Alma", "Körte", sep="; ", end=" - ")
    print("Hello", "Alma", "Körte", sep="; ")


def sum_numbers():
    print(123 + 0b1011101 + 0o723 + 0x51da)


"""Filekezelés"""
def openfile():
    f = open("Logiscool Python Practice/adat/textfile.txt", "r", encoding="utf8") # v = filemegnyitás(file neve, hozzáférési mód, file kódolása)
    data = f.read()
    f.close()
    return data

def openfilechars():
    f = open("Logiscool Python Practice/adat/textfile.txt", "r", encoding="utf8")
    print(f.read(6))
    f.seek(100)
    print(f.read(6))
    f.close()

def openfilelines():
    f = open("Logiscool Python Practice/adat/textfile.txt", "r", encoding="utf8")
    lines = f.readlines()
    for l in range(len(lines)):
        if l % 2 == 0:
            print(lines[l], end=";")
    f.close()


def getdata(filename):
    f = open(filename, "r", encoding="utf8")
    lista = f.readlines()
    print(lista)
    f.close()
    return lista

def datasort():
    data = getdata("Logiscool Python Practice/adat/diakok.txt")
    for i in range(len(data)):
        data[i] = data[i].strip("\n").split(",")
    print(data)



def createfile(Filename):
    f = open(Filename+".txt","w")
    f.close()

def writeToFile(Filename):
    f = open(Filename+".txt","w+")
    f.write("Hello World")
    f.seek(0)
    print(f.read())
    f.close()

#writeToFile("Logiscool Python Practice/adat/diakok2")

"""csinálj egy függvényt ami létrehoz egy szamok.txt filet -> irjuk bele a számokat 1-100 + pontosvesszővel elválasztva"""

def add_numbers_to_file(Filename):
    f = open(Filename+".txt","w+")
    for i in range(100):
        f.write(str(i)+"; ")
    print(f.read())
    f.close()

add_numbers_to_file("Logiscool Python Practice/adat/szam")

"""CSV Filekezelés"""
def openCsv():
    csvfile = open("Logiscool Python Practice/adat/oscar_age_female.csv", newline='') # Filemegnyitás
    data = csv.reader(csvfile, delimiter=" ") # adatkiemelés -> mátrixba
    for row in data:
        print(' '.join(row))


def openWPandas():
    csvfile = pd.read_csv("Logiscool Python Practice/adat/oscar_age_female.csv") # Pandas könyvtár automatikusan felismeri és rendezi az adatokat
    print(csvfile.head(10)) # csak az első "10" sort adjuk vissza

def openCols():
    csvfile = pd.read_csv("Logiscool Python Practice/adat/oscar_age_female.csv") 
    print(csvfile.head(20))
    summ = csvfile["Age"].sum() # Az age oszlop értékeinek összege
    print("Az életkorok összege" ,str(summ), "év")


def averageAge():
    csvfile = pd.read_csv("Logiscool Python Practice/adat/oscar_age_female.csv")
    summ = csvfile["Age"].sum()
    rows = len(csvfile["Age"]) # sorok száma
    avg1 = summ/rows
    return avg1

def oldestWinner():
    csvfile = pd.read_csv("Logiscool Python Practice/adat/oscar_age_female.csv")
    max_age = max(csvfile["Age"])
    myrow = csvfile[csvfile["Age"] == max_age] # Sor megtalálása adott értékkel
    return myrow.iloc[0,4] # Egy adott sor adott oszlopának értéke

def findData():
    csvfile = pd.read_csv("Logiscool Python Practice/adat/oscar_age_female.csv", usecols=["Year", "Movie"])
    myRow = csvfile[csvfile["Movie"].str.contains("Fargo", case=False, na=False)]
    print(myRow)
    #print(str(myRow.iloc[0, 1]) + " won the Oscar in " + str(myRow.iloc[0, 0]))
    #print(str(myrow.iloc[0,2]) + "Won in:" + str(myrow.iloc[0,1]))


#print("Az életkorok átlaga:", str(averageAge()))
#print(oldestWinner())
#findData()