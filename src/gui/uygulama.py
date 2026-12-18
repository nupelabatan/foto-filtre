import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from PIL import Image, ImageTk
import numpy as np

from src.core import islemler as F


class Uygulama:

    def __init__(self, root):
        self.root = root
        self.root.title("Mini Foto Filtre Atölyesi")
        self.root.geometry("950x850")
        self.root.configure(bg="#20252b")

        ornek_yol = (
            Path(__file__).resolve().parents[2]
            / "ornek" / "manzara.png"
        )

        if ornek_yol.exists():
            self.orijinal = F.yukle(str(ornek_yol))
        else:
            self.orijinal = np.full(
                (300, 500, 3), 220, dtype=np.uint8
            )

        self.dizi = self.orijinal.copy()
        self.taban = self.dizi.copy()

        tk.Label(
            root,
            text="MİNİ FOTO FİLTRE ATÖLYESİ",
            font=("Arial", 20, "bold"),
            bg="#20252b",
            fg="white"
        ).pack(pady=10)

        self.resim_alani = tk.Label(
            root,
            bg="#20252b"
        )
        self.resim_alani.pack(pady=10)

        self._buton_cubugu([
            ("Aç", self.ac),
            ("Sıfırla", self.sifirla),
            ("Döndür", lambda: self.uygula(F.dondur)),
            ("Aynala", lambda: self.uygula(F.aynala)),
            ("Kaydet", self.kaydet),
        ])

        self._buton_cubugu([
            ("Gri", lambda: self.uygula(F.gri)),
            ("Parlak +", lambda: self.uygula(
                lambda d: F.parlaklik(d, 30))),
            ("Karart -", lambda: self.uygula(
                lambda d: F.parlaklik(d, -30))),
            ("Negatif", lambda: self.uygula(F.negatif)),
        ])

        self._buton_cubugu([
            ("Eşikle", lambda: self.uygula(F.esik)),
            ("Sepya", lambda: self.uygula(F.sepya)),
            ("Bulanık", lambda: self.uygula(F.bulanik)),
            ("Kenar", lambda: self.uygula(F.kenar)),
            ("Keskinleştir", lambda: self.uygula(
                F.keskinlestir)),
        ])

        self._buton_cubugu([
            ("Dikey Aynala", lambda: self.uygula(
                F.dikey_aynala)),
            ("Kırmızı Ton", lambda: self.uygula(
                F.kirmizi_ton)),
            ("Soğuk Ton", lambda: self.uygula(
                F.soguk_ton)),
        ])

        self._buton_cubugu([
            ("Kontrast", lambda: self.uygula(F.kontrast)),
            ("Kabartma", lambda: self.uygula(F.kabartma)),
            ("Yumuşatma", lambda: self.uygula(F.yumusat)),
        ])

        damga_cerceve = tk.Frame(
            root, bg="#20252b"
        )
        damga_cerceve.pack(pady=8)

        self.damga_metni = tk.Entry(
            damga_cerceve,
            width=30,
            font=("Arial", 11)
        )
        self.damga_metni.insert(0, "© Foto Filtre")
        self.damga_metni.pack(side=tk.LEFT, padx=5)

        tk.Button(
            damga_cerceve,
            text="Damga Ekle",
            command=lambda: self.uygula(
                lambda d: F.damga(
                    d, self.damga_metni.get()
                )
            ),
            bg="#34495e",
            fg="white"
        ).pack(side=tk.LEFT, padx=5)

        self.slider = tk.Scale(
            root,
            from_=-100,
            to=100,
            orient=tk.HORIZONTAL,
            label="Parlaklık Ayarı",
            length=400,
            command=self.kaydir,
            bg="#20252b",
            fg="white",
            highlightthickness=0
        )

        self.slider.set(0)
        self.slider.pack(pady=5)

        self.goster()

    def _buton_cubugu(self, butonlar):
        cerceve = tk.Frame(
            self.root,
            bg="#20252b"
        )
        cerceve.pack(pady=4)

        for metin, komut in butonlar:
            tk.Button(
                cerceve,
                text=metin,
                command=komut,
                width=13,
                font=("Arial", 10),
                bg="#34495e",
                fg="white",
                activebackground="#2980b9",
                activeforeground="white",
                cursor="hand2"
            ).pack(side=tk.LEFT, padx=4)

    def goster(self):
        resim = Image.fromarray(self.dizi)
        resim.thumbnail((800, 400))

        self.tk_resim = ImageTk.PhotoImage(resim)

        self.resim_alani.configure(
            image=self.tk_resim
        )

    def uygula(self, fonksiyon):
        self.dizi = fonksiyon(self.dizi)
        self.taban = self.dizi.copy()
        self.slider.set(0)
        self.goster()

    def kaydir(self, deger):
        self.dizi = F.parlaklik(
            self.taban,
            int(float(deger))
        )
        self.goster()

    def ac(self):
        yol = filedialog.askopenfilename(
            filetypes=[
                ("Görüntü Dosyaları", "*.png *.jpg *.jpeg *.bmp"),
                ("Tüm Dosyalar", "*.*")
            ]
        )

        if yol:
            try:
                self.orijinal = F.yukle(yol)
                self.dizi = self.orijinal.copy()
                self.taban = self.dizi.copy()
                self.slider.set(0)
                self.goster()

            except Exception as hata:
                messagebox.showerror(
                    "Hata", str(hata)
                )

    def sifirla(self):
        self.dizi = self.orijinal.copy()
        self.taban = self.dizi.copy()
        self.slider.set(0)
        self.goster()

    def kaydet(self):
        yol = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG", "*.png"),
                ("JPEG", "*.jpg"),
                ("BMP", "*.bmp")
            ]
        )

        if yol:
            try:
                F.kaydet(self.dizi, yol)

                messagebox.showinfo(
                    "Başarılı",
                    "Fotoğraf başarıyla kaydedildi."
                )

            except Exception as hata:
                messagebox.showerror(
                    "Hata", str(hata)
                )


def calistir():
    root = tk.Tk()
    Uygulama(root)
    root.mainloop()


if __name__ == "__main__":
    calistir()
