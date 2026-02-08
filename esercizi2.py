## 1. 
tuples = [(1,3), (2,1), (5,0)]
ordinata = sorted(tuples, key = lambda x : x[1])
print("Ordinata: ", ordinata)

## 2.
t = (1, 2, 3, 4, 5, 6)
pari = tuple(n for n in t if n%2 == 0)
print(pari)

## 3.
t = (1, 2, 3, 4)
invertita = tuple(reversed(t))
print("Invertita: ", invertita)

## 4.
stringa = "Programmazione"
tupla = tuple(set(stringa))
print(tupla)

## 5.
a = (1,2)
b = (3,4)
c = list(zip( a, b))
print(c)

## 6.
A = {1, 2, 3}
B = {3, 4, 5}
C = {5, 6}
differenza = A ^ B ^ C
print("La differenza simmetrica fra A, B e C è: ", differenza)

## 7.
frase = "Ciao come stai? Ciao tutto bene!"
uniche = set(frase.split())
print("Parole uniche: ", uniche)

## 8
liste = [(1,2,3), (3,4,5), (6,7)]
unione = set().union(*map(set, liste))
print("Unione: ", unione)
