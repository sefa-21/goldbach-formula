"""Pmin / Qmax formülü için basit arayüz."""
import tkinter as tk
from tkinter import ttk

from goldbach_formul import Pmin, Qmax, tum_ikililer, ikili_sayisi

LISTE_SINIRI = 1000


def hesapla(event=None):
    metin = giris.get().strip()
    try:
        sayi = int(metin)
        p, q = Pmin(sayi), Qmax(sayi)
    except ValueError:
        sonuc.set("Lütfen 6 veya daha büyük bir çift sayı girin.")
        baslik.set("Tüm asal ikililer:")
        ikililer.delete(0, tk.END)
        return

    sonuc.set(f"Pmin({sayi}) = {p}     Qmax({sayi}) = {q}\n\n{sayi} = {p} + {q}")

    toplam = ikili_sayisi(sayi)
    gosterilen = tum_ikililer(sayi, LISTE_SINIRI)
    baslik.set(f"Tüm asal ikililer: {toplam} adet"
               + (f" (ilk {LISTE_SINIRI} gösteriliyor)" if toplam > LISTE_SINIRI else ""))
    ikililer.delete(0, tk.END)
    ikililer.insert(tk.END, *(f"{a} + {b}" for a, b in gosterilen))


pencere = tk.Tk()
pencere.title("Goldbach - Asal İkili Formülü")
pencere.geometry("420x420")
pencere.resizable(False, False)

ana = ttk.Frame(pencere, padding=16)
ana.pack(fill="both", expand=True)

ttk.Label(ana, text="2n ≥ 6 çift sayı:", font=("Segoe UI", 11)).pack(anchor="w")

satir = ttk.Frame(ana)
satir.pack(fill="x", pady=(4, 12))
giris = ttk.Entry(satir, font=("Segoe UI", 12))
giris.pack(side="left", fill="x", expand=True)
giris.bind("<Return>", hesapla)
ttk.Button(satir, text="Hesapla", command=hesapla).pack(side="left", padx=(8, 0))

sonuc = tk.StringVar(value="Bir sayı girip Hesapla'ya basın.")
ttk.Label(ana, textvariable=sonuc, font=("Segoe UI", 12, "bold"),
          justify="left").pack(anchor="w", pady=(0, 12))

baslik = tk.StringVar(value="Tüm asal ikililer:")
ttk.Label(ana, textvariable=baslik, font=("Segoe UI", 10)).pack(anchor="w")
ikililer = tk.Listbox(ana, font=("Consolas", 11), height=10)
ikililer.pack(fill="both", expand=True, pady=(4, 0))

giris.focus()
pencere.mainloop()
