#Projekt z fizyki

Ten projekt dotyczy drgań wymuszonych. Program został napisany w Pythonie i korzysta ze wzoru na amplitudę drgań wymuszonych.

Program pobiera od użytkownika dane:

masę oscylatora,
współczynnik sprężystości,
siłę wymuszającą,
częstotliwość siły wymuszającej,
współczynnik tłumienia.

Na podstawie tych danych program oblicza amplitudę drgań nietłumionych i wypisuje wynik w konsoli.

Program tworzy też dwa wykresy. Pierwszy wykres pokazuje zależność amplitudy od częstotliwości wymuszającej. Drugi wykres pokazuje energię drgań tłumionych i nietłumionych na jednym wykresie.

Do wykonania wykresów zostały użyte biblioteki numpy i matplotlib. Biblioteka math została użyta do obliczeń matematycznych, na przykład do pierwiastka i liczby pi.

Program sprawdza też, czy użytkownik wpisał poprawne dane. Jeżeli podana wartość nie jest liczbą albo jest niepoprawna, program pokazuje komunikat i prosi o ponowne wpisanie danych.