# ZADANIE 9.3
# Zaimplementować uproszczoną wersję gry Snake. Wąż ma rozmiar jednego kwadratu,
# porusza się ruchem jednostajnym w kierunku poziomym lub pionowym, zmiana kierunku
# (skręt) następuje po naciśnięciu kursora. Zabroniony jest ruch wstecz (koniec gry).
# Zakładamy, że plansza ma periodyczne warunki brzegowe.
# Zadaniem gracza jest poruszanie wężem i zjadanie pożywnych owoców, które pojawiają
# się losowo na planszy i żyją określony czas. W każdym momencie na planszy może być
# obecny najwyżej jeden owoc. Gra kończy się po określonym czasie lub po niedozwolonym
# ruchu. Wynik gry to stan licznika owoców.
# Można wprowadzić dwa rodzaje owoców, o różnych kolorach: owoce pożywne i owoce zatrute.
# Po zjedzeniu zatrutego owocu można karać gracza odjęciem punktów lub zakończyć grę.
# Można wprowadzić okresowe zwiększanie prędkości węża.
# Można wprowadzić wydłużanie węża po zjedzeniu pożywnego owocu, a skracanie po zjedzeniu
# owocu zatrutego.


import random
import tkinter as tk

ROZMIAR = 20
KRATKA = 25
KROK = 150
CZAS_GRY = 60000
CZAS_OWOCU = 5000

KIERUNKI = {
    "Up": [0, -1],
    "Down": [0, 1],
    "Left": [-1, 0],
    "Right": [1, 0],
}


class Gra:

    def __init__(self, root):
        self.root = root
        self.plansza = tk.Canvas(root, width=ROZMIAR * KRATKA, height=ROZMIAR * KRATKA, bg="black")
        self.plansza.pack()
        self.napis = tk.Label(root, text="")
        self.napis.pack()
        self.x = ROZMIAR // 2
        self.y = ROZMIAR // 2
        self.dx = 1
        self.dy = 0
        self.owoc = None
        self.czas_owocu = 0
        self.licznik = 0
        self.czas = CZAS_GRY
        self.koniec = False
        root.bind("<Key>", self.klawisz)
        self.nowy_owoc()
        self.krok()

    def klawisz(self, event):
        if self.koniec or event.keysym not in KIERUNKI:
            return
        dx = KIERUNKI[event.keysym][0]
        dy = KIERUNKI[event.keysym][1]
        if dx == -self.dx and dy == -self.dy:
            self.zakoncz("ruch wstecz")
            return
        self.dx = dx
        self.dy = dy

    def nowy_owoc(self):
        x = random.randrange(ROZMIAR)
        y = random.randrange(ROZMIAR)
        while x == self.x and y == self.y:
            x = random.randrange(ROZMIAR)
            y = random.randrange(ROZMIAR)
        self.owoc = [x, y]
        self.czas_owocu = CZAS_OWOCU

    def krok(self):
        if self.koniec:
            return
        self.x = (self.x + self.dx) % ROZMIAR
        self.y = (self.y + self.dy) % ROZMIAR
        if self.owoc == [self.x, self.y]:
            self.licznik += 1
            self.owoc = None
        else:
            self.czas_owocu -= KROK
            if self.czas_owocu <= 0:
                self.owoc = None
        if self.owoc is None:
            self.nowy_owoc()
        self.czas -= KROK
        self.rysuj()
        if self.czas <= 0:
            self.zakoncz("koniec czasu")
            return
        self.root.after(KROK, self.krok)

    def kwadrat(self, x, y, kolor):
        self.plansza.create_rectangle(x * KRATKA, y * KRATKA, (x + 1) * KRATKA, (y + 1) * KRATKA, fill=kolor)

    def rysuj(self):
        self.plansza.delete("all")
        self.kwadrat(self.owoc[0], self.owoc[1], "red")
        self.kwadrat(self.x, self.y, "green")
        self.napis.config(text=f"owoce: {self.licznik}    czas: {self.czas // 1000} s")

    def zakoncz(self, powod):
        self.koniec = True
        srodek = ROZMIAR * KRATKA // 2
        self.plansza.create_text(srodek, srodek, text=f"KONIEC GRY ({powod})\nwynik: {self.licznik}",
                                 fill="white", font=("Arial", 20), justify="center")


root = tk.Tk()
root.title("Snake")
Gra(root)
root.mainloop()
