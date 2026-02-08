## 1.
A = {"Anna", "Luca", "Marco"}
B = {"Luca", "Sara", "Marco"}
print("Entrambi: ", A & B)
print("Solo A: ", A - B)
print("Totale unici: ", len(A|B))

## 2.
import random
numeri = {random.randint(1,20) for _ in range(10)}
print("Set casuale: ", numeri)

## 3.
frase = "ciao come stai ciao tutto bene"
parole = frase.split()
conteggio = {}
for p in parole:
    conteggio[p] = conteggio.get(p,0) + 1
print("Conteggio parole: ", conteggio)

## 4.
d = {"a":1, "b":2, "c":3}
inverso = dict( (k,v) for v,k in d.items())
print(inverso)
inverso = {v:k for k,v in d.items()}
print(inverso)

## 5.
keys = ["nome", "età", "città"]
values = ["Anna", 25, "Lucca"]
d = {k:v for k,v in zip(keys,values)}
print(d)
d = dict(zip(keys,values))
print(d)

## 6.
parole = ["ciao", "come", "va", "ora"]
gruppi = {}
for p in parole:
    gruppi.setdefault(len(p),[]).append(p)
print("Raggruppate: ", gruppi)

## 7.
testo = "programmazione"
freq = {}
for c in testo:
    freq[c]=freq.get(c,0)+1
print("Frequenza: ",freq)