import customtkinter as ctk
import requests
import threading

URL = "http://api.nbp.pl/api/exchangerates/tables/A/?format=json"

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class Aplikacja(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Przelicznik walut NBP")
        self.geometry("420x330")

        self.ramka = ctk.CTkFrame(self)
        self.ramka.pack(pady=30, padx=30, fill="both", expand=True)

        self.tytul = ctk.CTkLabel(self.ramka, text="Przelicznik PLN", font=("Arial", 22))
        self.tytul.pack(pady=10)

        self.kwota = ctk.CTkEntry(self.ramka, placeholder_text="Kwota w PLN", width=200)
        self.kwota.pack(pady=10)

        self.waluta = ctk.CTkOptionMenu(self.ramka, values=["USD", "EUR", "GBP", "CHF", "JPY"])
        self.waluta.pack(pady=10)

        self.przycisk = ctk.CTkButton(self.ramka, text="Przelicz", command=self.start)
        self.przycisk.pack(pady=15)

        self.wynik = ctk.CTkLabel(self.ramka, text="")
        self.wynik.pack(pady=10)

        self.data = ctk.CTkLabel(self.ramka, text="")
        self.data.pack()

    def start(self):
        t = threading.Thread(target=self.przelicz)
        t.start()

    def przelicz(self):
        try:
            kwota = float(self.kwota.get())
            kod = self.waluta.get()

            r = requests.get(URL)
            dane = r.json()

            kursy = dane[0]["rates"]
            data = dane[0]["effectiveDate"]

            kurs = [x["mid"] for x in kursy if x["code"] == kod][0]

            wynik = kwota / kurs

            self.wynik.configure(text=f"{kwota:.2f} PLN = {wynik:.2f} {kod}")
            self.data.configure(text=f"Data kursu: {data}")

        except:
            self.wynik.configure(text="Błąd danych")


app = Aplikacja()
app.mainloop()