lista_competitori = []

import json
nume_fisier = 'competitori.json'
try:
    with open(nume_fisier, 'r', encoding= 'utf-8') as fisier:
        lista_competitori = json.load(fisier)
except FileNotFoundError:
    print(f"Fișierul '{nume_fisier}' nu a fost găsit. Verifică dacă este în același folder!")
except json.JSONDecodeError:
    print("Fișierul nu este un fisier JSON valid.")



def adaugare_competitor(lista_competitori):
    print("\nSe adauga un competitor nou")
    nume = input("Introduceti numele: ").strip()
    while not nume:
        print("Nu este posibila adaugarea fara nume!")
        nume = input("Introduceti numele: ").strip()
    while True:
        try:
            punctaj = int(input("Introduceti punctajul: "))
            break
        except ValueError:
            print("Punctajul trebuie sa fie un numar intreg pozitiv!")
    while True:
        try:
            timp =int(input("Introduceti timpul: "))
            break
        except ValueError:
            print("Introduceti un numar valid, in secunde!")
    competitor_nou = {
        "nume" : nume,
        "punctaj" : punctaj,
        "timp" : timp
    }
    lista_competitori.append(competitor_nou)
    print(f"\nCompetitorul {nume} a fost adaugat cu succes\n")

def afisare_competitori(lista_competitori):
    if not lista_competitori:
        print("LISTA ESTE GOALA!")
    else:
        for competitor in lista_competitori:
            print(f"Nume: {competitor['nume']}")
            print(f"Punctajul: {competitor['punctaj']}")
            print(f"Timpul: {competitor['timp']}")
            print("\n")



def actualizare_rezultate(lista_competitori):
    nume_actualizare = input("Introduceti numele pentru care sa actualizati rezultatetele: ").strip()
    gasit = False
    for competitor in lista_competitori:
        if competitor['nume'] == nume_actualizare:
            gasit = True
            try:
                competitor['punctaj'] = int(input("Introduceti punctajul nou: "))
                competitor['timp'] = int(input("Introduceti noul timpul: "))
                print(f"Rezultatele au fost actualizate cu succes!\n")
            except ValueError:
                print("Introduceti doar numere intregi!")
            break
    if not gasit:
        print("Acest nume nu se gaseste in lista competitorilor!\n")


def quicksortare(lista_competitori):
    if len(lista_competitori) <= 1:
        return lista_competitori
    else:
        pivot = lista_competitori[len(lista_competitori) // 2]
        primii = []
        egali = []
        ultimii = []
        for competitor in lista_competitori:
            if (competitor['punctaj'] > pivot['punctaj']) or  (competitor['punctaj'] == pivot['punctaj'] and competitor['timp'] < pivot['timp']) or  (competitor['punctaj'] == pivot['punctaj'] and competitor['timp'] == pivot['timp'] and competitor['nume'] < pivot['nume']):
                primii.append(competitor)
            elif competitor['punctaj'] == pivot['punctaj'] and competitor['timp'] == pivot['timp'] and competitor['nume'] == pivot['nume']:
                egali.append(competitor)
            else:
                ultimii.append(competitor)
    return quicksortare(primii) + egali + quicksortare(ultimii)

def clasament(lista_competitori):
    print("---CLASAMENT---")
    print(f"{'Loc':<5} {'Nume':<20} {'Punctaj':<8} {'Timp'}")
    print("-" * 45)
    if len(lista_competitori) ==0:
        print("\nLISTA ESTE GOALA!")
        return
    loc_afisat =1
    for i in range(len(lista_competitori)):
        competitor_curent = lista_competitori[i]
        if i >0:
            competitor_anterior= lista_competitori[i-1]
            if competitor_curent['punctaj'] == competitor_anterior['punctaj'] and competitor_curent['timp'] == competitor_anterior['timp']:
                pass
            else:
                loc_afisat = i+1
        print(f"{loc_afisat:<5} {competitor_curent['nume']:<20} {competitor_curent['punctaj']:<8} {competitor_curent['timp']}")


def statistici(lista_competitori):
    if not lista_competitori:
        print("LISTA ESTE GOALA!")
        return
    numar_total = len(lista_competitori)
    punctaj_min= min(comp['punctaj'] for comp in lista_competitori)
    punctaj_max=max(comp['punctaj'] for comp in lista_competitori)
    suma = sum(comp["punctaj"] for comp in lista_competitori)
    medie= suma/len(lista_competitori)
    cel_mai_bun=min(comp['timp'] for comp in lista_competitori)
    print("\n---Statistici---")
    print(f"Număr total de competitori: {numar_total}")
    print(f"Punctaj maxim: {punctaj_max}")
    print(f"Punctaj minim: {punctaj_min}")
    print(f"Media punctajelor: {medie:.2f}")
    print(f"Cel mai bun timp: {cel_mai_bun} secunde")


if __name__ == "__main__":
    while True:
        print("---MENIU PRINCIPAL---")
        print("1. Afisarea competitorilor")
        print("2. Adaugarea unui competitor nou")
        print("3. Actualizarea rezultatelor unui competitor existent")
        print("4. Sortare")
        print("5. Afisare clasament")
        print("6. Statistici")
        print("7 .IESIRE DIN PROGRAM")
        print("-----------------------------------------------------")

        optiune = input("Alegeti o optiune:")
        if optiune == "1":
            afisare_competitori(lista_competitori)
        elif optiune == "2":
            adaugare_competitor(lista_competitori)
        elif optiune == "3":
            actualizare_rezultate(lista_competitori)
        elif optiune == "4":
            lista_competitori = quicksortare(lista_competitori)
        elif optiune == "5":
            clasament(lista_competitori)
        elif optiune == "6":
            statistici(lista_competitori)
        elif optiune == "7":
            break


