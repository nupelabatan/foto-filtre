import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from PIL import Image, ImageTk
import numpy as np

from src.core import islemler as F


class Uygulama:

    def __init__(self, kok):
        self.kok = kok
        self.kok.title("Mini Foto Filtre")
        self.kok.geometry("850x720")
        self.kok.configure(bg="#20252b")

        # Örnek fotoğrafı yükle
        yol = Path(__file__).resolve().parents[2] / "ornek" / "manzara.png"

        if yol.exists():
            self.orijinal = F.yukle(str(yol))
        else:
            self.orijinal = np.full(
                (300, 500, 3), 220, dtype=np.uint8
            )

        self.dizi = self.orijinal.copy()
        self.taban = self.dizi.copy()

        # Başlık
        tk.Label(
            kok,
            text="Mini Foto Filtre",
            font=("Arial", 22, "bold"),
            bg="#20252b",
            fg="white"
        ).pack(pady=10)

        # Üst butonlar
        self._buton_cubugu([
            ("Aç", self.ac),
            ("Sıfırla", self.sifirla),
            ("Döndür", lambda: self.uygula(F.dondur)),
            ("Aynala", lambda: self.uygula(F.aynala)),
            ("Kaydet", self.kaydet)
        ])

        # Fotoğraf gösterme alanı
        self.resim_etiketi = tk.Label(
            kok, bg="#20252b"
        )
        self.resim_etiketi.pack(pady=10)

        # Birinci filtre satırı
        self._buton_cubugu([
            ("Gri", lambda: self.uygula(F.gri)),
            ("Parlak +", lambda: self.uygula(
                lambda d: F.parlaklik(d, 40))),
            ("Karart -", lambda: self.uygula(
                lambda d: F.parlaklik(d, -40))),
            ("Negatif", lambda: self.uygula(F.negatif))
        ])

        # İkinci filtre satırı
        self._buton_cubugu([
            ("Eşikle", lambda: self.uygula(F.esik)),
            ("Sepya", lambda: self.uygula(F.sepya)),
            ("Bulanık", lambda: self.uygula(F.bulanik)),
            ("Kenar", lambda: self.uygula(F.kenar)),
            ("Keskinleştir",
             lambda: self.uygula(F.keskinlestir))
        ])

        # Damga alanı
        cerceve = tk.Frame(kok, bg="#20252b")
        cerceve.pack(pady=8)

        self.damga_metni = tk.Entry(
            cerceve, width=24
        )
        self.damga_metni.insert(0, "© Adınız")
        self.damga_metni.pack(side="left", padx=5)

        tk.Button(
            cerceve,
            text="Damga Ekle",
            command=self.damgala
        ).pack(side="left", padx=5)

        # Canlı parlaklık kaydırıcısı
        self.kaydirici = tk.Scale(
            kok,
            from_=-100,
            to=100,
            orient="horizontal",
            label="Parlaklık",
            length=350,
            command=self.kaydir,
            bg="#20252b",
            fg="white",
            highlightthickness=0
        )
        self.kaydirici.pack(pady=5)

        self.goster()

    # Buton oluşturma
    def _buton_cubugu(self, butonlar):
        cerceve = tk.Frame(
            self.kok, bg="#20252b"
        )
        cerceve.pack(pady=4)

        for metin, fonksiyon in butonlar:
            tk.Button(
                cerceve,
                text=metin,
                command=fonksiyon,
                width=13,
                bg="#364554",
                fg="white",
                font=("Arial", 10)
            ).pack(side="left", padx=3)

    # Fotoğrafı ekranda göster
    def goster(self):
        im = Image.fromarray(self.dizi)
        im.thumbnail((760, 400))

        self.tk_resim = ImageTk.PhotoImage(im)

        self.resim_etiketi.config(
            image=self.tk_resim
        )

    # Filtre uygula
    def uygula(self, fn):
        self.dizi = fn(self.dizi)
        self.taban = self.dizi.copy()
        self.kaydirici.set(0)
        self.goster()

    # Damga ekle
    def damgala(self):
        metin = self.damga_metni.get()
        self.uygula(
            lambda d: F.damga(d, metin)
        )

    # Canlı parlaklık
    def kaydir(self, deger):
        self.dizi = F.parlaklik(
            self.taban, int(float(deger))
        )
        self.goster()

    # Fotoğraf aç
    def ac(self):
        yol = filedialog.askopenfilename(
            filetypes=[
                ("Fotoğraflar", "*.png *.jpg *.jpeg *.bmp"),
                ("Tüm dosyalar", "*.*")
            ]
        )

        if yol:
            try:
                self.orijinal = F.yukle(yol)
                self.sifirla()
            except Exception as hata:
                messagebox.showerror("Hata", str(hata))

    # Orijinal fotoğrafa dön
    def sifirla(self):
        self.dizi = self.orijinal.copy()
        self.taban = self.dizi.copy()
        self.kaydirici.set(0)
        self.goster()

    # Fotoğraf kaydet
    def kaydet(self):
        yol = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG", "*.png"),
                ("JPEG", "*.jpg")
            ]
        )

        if yol:
            try:
                F.kaydet(self.dizi, yol)
                messagebox.showinfo(
                    "Başarılı",
                    "Fotoğraf kaydedildi!"
                )
            except Exception as hata:
                messagebox.showerror("Hata", str(hata))


def calistir():
    kok = tk.Tk()
    Uygulama(kok)
    kok.mainloop()