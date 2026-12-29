import random
import tkinter as tk
from tkinter import messagebox

# Spēles iestatījumi
MERKIS = 25


class KaulinuSpele:
    def __init__(self, logs):
        self.logs = logs
        self.logs.title("Kauliņu cīņa līdz 25")
        self.logs.geometry("460x420")
        self.logs.resizable(False, False)
        self.logs.configure(bg="#F4F6F9")

        # Spēles stāvokļa mainīgie
        self.kopejie_punkti = 0
        self.gajiena_punkti = 0
        self.gajiena_nr = 1
        self.spele_beigusies = False

        # Galvenais virsraksts
        virsraksts = tk.Label(
            logs,
            text="KAULIŅU CĪŅA LĪDZ 25",
            font=("Arial", 16, "bold"),
            bg="#F4F6F9",
            fg="#1F4E79",
        )
        virsraksts.pack(pady=(15, 10))

        # Rezultātu panelis
        info_ramis = tk.Frame(logs, bg="#FFFFFF", bd=1, relief="solid")
        info_ramis.pack(padx=20, pady=5, fill="x")

        self.kopejie_label = tk.Label(
            info_ramis,
            text=f"Kopējie punkti: 0 / {MERKIS}",
            font=("Arial", 12, "bold"),
            bg="#FFFFFF",
            fg="#262626",
        )
        self.kopejie_label.grid(row=0, column=0, padx=15, pady=8, sticky="w")

        self.gajiens_nr_label = tk.Label(
            info_ramis,
            text="Gājiens Nr.: 1",
            font=("Arial", 12),
            bg="#FFFFFF",
            fg="#595959",
        )
        self.gajiens_nr_label.grid(row=0, column=1, padx=15, pady=8, sticky="e")

        self.gajiena_punkti_label = tk.Label(
            info_ramis,
            text="Gājiena punkti (nenostiprinātie): 0",
            font=("Arial", 11),
            bg="#FFFFFF",
            fg="#1F4E79",
        )
        self.gajiena_punkti_label.grid(row=1, column=0, columnspan=2, padx=15, pady=(0, 8), sticky="w")

        info_ramis.grid_columnconfigure(0, weight=1)
        info_ramis.grid_columnconfigure(1, weight=1)

        # Kauliņa attēlošanas laukums
        self.kaulins_label = tk.Label(
            logs,
            text="?",
            font=("Arial", 44, "bold"),
            width=4,
            height=2,
            bg="#FFFFFF",
            fg="#1F4E79",
            bd=2,
            relief="groove",
        )
        self.kaulins_label.pack(pady=15)

        # Statusa paziņojums
        self.statuss_label = tk.Label(
            logs,
            text="Nospied «Mest kauliņu», lai sāktu spēli!",
            font=("Arial", 10),
            bg="#F4F6F9",
            fg="#333333",
            wraplength=400,
            justify="center",
        )
        self.statuss_label.pack(pady=5)

        # Pogu panelis
        pogu_ramis = tk.Frame(logs, bg="#F4F6F9")
        pogu_ramis.pack(pady=18)

        self.mest_poga = tk.Button(
            pogu_ramis,
            text="Mest kauliņu",
            font=("Arial", 11, "bold"),
            bg="#1F4E79",
            fg="#FFFFFF",
            width=14,
            command=self.mest_kaulinu,
        )
        self.mest_poga.grid(row=0, column=0, padx=6)

        self.saglabat_poga = tk.Button(
            pogu_ramis,
            text="Saglabāt punktus",
            font=("Arial", 11),
            bg="#2E7D32",
            fg="#FFFFFF",
            width=15,
            state="disabled",
            command=self.saglabat_punktus,
        )
        self.saglabat_poga.grid(row=0, column=1, padx=6)

        self.jauna_poga = tk.Button(
            logs,
            text="Jauna spēle",
            font=("Arial", 10),
            bg="#E0E0E0",
            fg="#262626",
            width=14,
            command=self.jauna_spele,
        )
        self.jauna_poga.pack(pady=(0, 10))

    def atjaunot_skatu(self):
        """Atjauno punktu un gājiena uzrakstus logā."""
        self.kopejie_label.config(text=f"Kopējie punkti: {self.kopejie_punkti} / {MERKIS}")
        self.gajiens_nr_label.config(text=f"Gājiens Nr.: {self.gajiena_nr}")
        self.gajiena_punkti_label.config(
            text=f"Gājiena punkti (nenostiprinātie): {self.gajiena_punkti}"
        )

    def mest_kaulinu(self):
        """Izmet kauliņu (1..6) un apstrādā spēles loģiku."""
        if self.spele_beigusies:
            return

        skaitlis = random.randint(1, 6)
        self.kaulins_label.config(text=str(skaitlis))

        if skaitlis == 1:
            self.gajiena_punkti = 0
            self.gajiena_nr += 1
            self.saglabat_poga.config(state="disabled")
            self.statuss_label.config(
                text="Izkrita 1! Gājiena punkti sadega. Sākas nākamais gājiens.",
                fg="#B71C1C",
            )
        else:
            self.gajiena_punkti += skaitlis
            self.saglabat_poga.config(state="normal")
            self.statuss_label.config(
                text=f"Izkrita {skaitlis}. Vari mest vēlreiz vai saglabāt punktus!",
                fg="#333333",
            )

        self.atjaunot_skatu()

    def saglabat_punktus(self):
        """Pieskaita gājiena punktus kopējiem un pārbauda uzvaru."""
        if self.spele_beigusies or self.gajiena_punkti == 0:
            return

        self.kopejie_punkti += self.gajiena_punkti
        saglabatie = self.gajiena_punkti
        self.gajiena_punkti = 0
        self.saglabat_poga.config(state="disabled")

        if self.kopejie_punkti >= MERKIS:
            self.spele_beigusies = True
            self.mest_poga.config(state="disabled")
            self.atjaunot_skatu()
            self.statuss_label.config(
                text=f"Uzvara! Tu sasniedzi {self.kopejie_punkti} punktus {self.gajiena_nr} gājienos.",
                fg="#2E7D32",
            )
            messagebox.showinfo(
                "Spēle beigusies",
                f"Apsveicam! Tu uzvarēji ar {self.kopejie_punkti} punktiem {self.gajiena_nr} gājienos!",
            )
        else:
            self.gajiena_nr += 1
            self.statuss_label.config(
                text=f"Saglabāti {saglabatie} punkti. Sākas {self.gajiena_nr}. gājiens.",
                fg="#1F4E79",
            )
            self.atjaunot_skatu()

    def jauna_spele(self):
        """Atiestata spēli sākuma stāvoklī."""
        self.kopejie_punkti = 0
        self.gajiena_punkti = 0
        self.gajiena_nr = 1
        self.spele_beigusies = False

        self.kaulins_label.config(text="?")
        self.statuss_label.config(
            text="Nospied «Mest kauliņu», lai sāktu spēli!",
            fg="#333333",
        )
        self.mest_poga.config(state="normal")
        self.saglabat_poga.config(state="disabled")
        self.atjaunot_skatu()


if __name__ == "__main__":
    galvenais_logs = tk.Tk()
    spele = KaulinuSpele(galvenais_logs)
    galvenais_logs.mainloop()
