import math
import numpy as np
import matplotlib.pyplot as plt


def wpisz_liczbe(napis, moze_byc_zero=False):
    while True:
        try:
            x = input(napis)
            x = x.replace(",", ".")
            x = float(x)

            if moze_byc_zero:
                if x >= 0:
                    return x
            else:
                if x > 0:
                    return x

            print("Wpisz liczbę większą od zera.")
        except:
            print("Błąd, to nie jest dobra liczba.")


def amplituda(m, k, F0, f, b):
    omega = 2 * math.pi * f
    omega0 = math.sqrt(k / m)

    mianownik = math.sqrt((omega**2 - omega0**2)**2 + (b * omega / m)**2)

    if mianownik == 0:
        return math.inf

    A = (F0 / m) / mianownik
    return A


print("Projekt z fizyki")
print("Drgania wymuszone")
print()

m = wpisz_liczbe("Podaj mase m: ")
k = wpisz_liczbe("Podaj wspolczynnik sprezystosci k: ")
F0 = wpisz_liczbe("Podaj sile F0: ")
f = wpisz_liczbe("Podaj czestotliwosc f: ")
b = wpisz_liczbe("Podaj wspolczynnik tlumienia b: ", True)

print()

wynik = amplituda(m, k, F0, f, 0)

print("Amplituda drgan nietlumionych wynosi:")
print(wynik)

omega0 = math.sqrt(k / m)
f0 = omega0 / (2 * math.pi)

print("Czestotliwosc rezonansowa:")
print(f0)

# zakres do wykresow
czestotliwosci = np.linspace(0.01, f0 * 5 + 1, 500)

# pierwszy wykres
amplitudy = []

for x in czestotliwosci:
    amplitudy.append(amplituda(m, k, F0, x, b))

plt.figure()
plt.plot(czestotliwosci, amplitudy)
plt.title("Amplituda w zaleznosci od czestotliwosci")
plt.xlabel("czestotliwosc f [Hz]")
plt.ylabel("amplituda A [m]")
plt.grid()
plt.show()

# drugi wykres
energia_t = []
energia_n = []

for x in czestotliwosci:
    A_t = amplituda(m, k, F0, x, b)
    A_n = amplituda(m, k, F0, x, 0)

    E_t = 0.5 * k * A_t**2
    E_n = 0.5 * k * A_n**2

    energia_t.append(E_t)

    # bez tego wykres nietlumiony czasem jest za duzy przy rezonansie
    if E_n > 10 * max(energia_t):
        energia_n.append(None)
    else:
        energia_n.append(E_n)

plt.figure()
plt.plot(czestotliwosci, energia_t, label="tlumione")
plt.plot(czestotliwosci, energia_n, label="nietlumione")
plt.title("Energia drgan")
plt.xlabel("czestotliwosc f [Hz]")
plt.ylabel("energia E [J]")
plt.grid()
plt.legend()
plt.show()
