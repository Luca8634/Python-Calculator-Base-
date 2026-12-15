import math

def ctg(x):
    return 1 / math.tan(x)


def arcctg(x):
    return math.pi / 2 - math.atan(x)


def radical(n, x):
    if n == 0:
        raise ValueError("ordinul radicalului nu poate fi 0")
    if x < 0:
        if n % 2 == 1:
            return -((-x) ** (1 / n))
        raise ValueError("radical de ordin par din numar negativ")
    return x ** (1 / n)

FUNCTII = {
    "sin": math.sin,
    "cos": math.cos,
    "tg": math.tan,
    "ctg": ctg,
    "arcsin": math.asin,
    "arccos": math.acos,
    "arctg": math.atan,
    "arcctg": arcctg,
    "sh": math.sinh,
    "ch": math.cosh,
    "exp": math.exp,
    "ln": math.log,
    "lg": math.log10,
    "modul": abs,
}


def citeste_numar(mesaj):
    while True:
        text = input(mesaj).strip().lower()
        if text == "pi":
            return math.pi
        if text == "e":
            return math.e
        try:
            return float(text.replace(",", "."))
        except ValueError:
            print("Nu e un numar valid, incearca din nou.")


def afiseaza_meniu():
    print("Operatii cu doua numere:")
    print("  +   -   *   /   ^ (putere)   sqrt (radical de ordin n)   log (logaritm in baza b)")
    print("Functii aplicate pe rezultatul curent:")
    print("Functii:\n sin\n cos\n tg\n ctg\n arcsin\n arccos\n arctg\n arcctg\n sh\n ch\n exp\n ln\n lg\n modul\n\n")
    print("Alte comenzi: meniu, reset, gata")
    print("La numere poti scrie si pi sau e.")

print("=== Calculator stiintific (ver 1.4, fara ordinea operatiilor) ===")
print("Operatiile se fac pe rand, de la stanga la dreapta.")
afiseaza_meniu()

rezultat = citeste_numar("Primul numar: ")

while True:
    print("Rezultat curent:", round(rezultat, 10))
    op = input("Operatie: ").strip().lower()

    if op == "gata":
        break
    elif op == "meniu":
        afiseaza_meniu()
    elif op == "reset":
        rezultat = citeste_numar("Numar nou: ")
    else:
        try:
            if op in FUNCTII:
                rezultat = FUNCTII[op](rezultat)
            elif op == "+":
                rezultat = rezultat + citeste_numar("Adun: ")
            elif op == "-":
                rezultat = rezultat - citeste_numar("Scad: ")
            elif op == "*":
                rezultat = rezultat * citeste_numar("Inmultesc cu: ")
            elif op == "/":
                rezultat = rezultat / citeste_numar("Impart la: ")
            elif op == "^":
                rezultat = math.pow(rezultat, citeste_numar("La puterea: "))
            elif op == "sqrt":
                n = citeste_numar("Ordinul radicalului: ")
                rezultat = radical(n, rezultat)
            elif op == "log":
                baza = citeste_numar("Baza logaritmului: ")
                rezultat = math.log(rezultat, baza)
            else:
                print("Operatie necunoscuta. Scrie 'meniu' pentru lista.")
        except (ValueError, ZeroDivisionError, OverflowError) as eroare:
            print("Eroare:", eroare)
            print("Rezultatul ramane neschimbat.")

print("Programul s-a terminat")
