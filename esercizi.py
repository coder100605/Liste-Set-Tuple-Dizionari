## 1.
A = {1, 2, 3, 4, 5} 
B = {4, 5, 6, 7, 8}
print(A^B)

## 2.
numeri ={1, 1, 2, 2, 2, 3, 4, 5}
print(numeri)

## 3.
s = {"a", "b"}
s.add("c")
print(s)

## 4.
a = {1, 2, 3}
b = {3, 4, 5}
print( a & b)

## 5.
a = {1, 2, 3}
b = {3, 4, 5}
print( b - a)

## 6.
s = {"mela","arancia"}
print("mela" in s)
print("pera" in s)

## 7.
corso_A = {"Alessandro", "Bartolomeo", "Carlo", "Davide", "Edoardo"}
corso_B = {"Carlo", "Federico", "Davide", "Bartolomeo"}
print("Solo A: ", corso_A - corso_B)
print("Solo B: ", corso_B - corso_A)
print("Almeno un corso: ", corso_A ^ corso_B)
print(f"Ci sono in totale {len(corso_A | corso_B)} studenti")

## 8. 
studente = {"nome" : "Edoardo", "età" : 20, "corso" : "Python"}
studente["età"] = 21
studente["matricola"] = 300000
corso = studente.get("corso","non specificato")
for chiave, valore in studente.items():
    print(f"{chiave} -> {valore}")

## 9.
numeri = [12, 7, 9, 18, 24, 5, 2]
somma_pari = sum(n for n in numeri if n % 2 == 0)
print(f"La somma dei numeri pari è {somma_pari}")

## 10.
lista = [1, 2, 2, 3, 4, 4, 5]
senza_dup = []
for x in lista:
    if x not in senza_dup:
        senza_dup.append(x)
print("Lista senza duplicati :", senza_dup)

## 11.
lista = [1, 2, 3, 4, 5]
k = 2
r_lista = lista[-k:] + lista[:-k]
print("Lista ruotata: ", r_lista)

## 12.
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7, 8]
intersezione = []
for x in a:
    if x in b:
        intersezione.append(x)
print("L'intersezione fra a e b è", intersezione)

## 13. 
coppie = [("a",1), ("b",2), ("c",3)]
dizionario  = dict(coppie)
print("Dizionario: ", dizionario)

## 14.
tuple = [(1,2), (3,4), (5,6)]
somma = sum(sum(x) for x in tuple)
print("Somma: ", somma)

## 15.
numeri = [12, 3, 45, 7, 9]
tupla = (min(numeri), max(numeri))
print("Il minimo e il massimo della lista sono:", tupla)
