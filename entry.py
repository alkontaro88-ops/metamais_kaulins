import tkinter as tk


class EntryPiemers:
    def __init__(self, logs):
        self.logs = logs
        self.logs.title("Darbs ar tk.Entry")
        self.logs.geometry("420x250")
        self.logs.resizable(False, False)
        self.logs.configure(bg="#F2F4F8")

        virsraksts = tk.Label(
            logs,
            text="IEVADES LAUKA (ENTRY) PIEMĒRS",
            font=("Arial", 13, "bold"),
            bg="#F2F4F8",
            fg="#1E293B",
        )
        virsraksts.pack(pady=(16, 10))

        tk.Label(
            logs,
            text="Ievadi savu vārdu:",
            font=("Arial", 10),
            bg="#F2F4F8",
            fg="#333333",
        ).pack()

        self.ievades_lauks = tk.Entry(
            logs,
            font=("Arial", 11),
            width=28,
            bd=2,
            relief="groove",
        )
        self.ievades_lauks.pack(pady=8)
        self.ievades_lauks.focus()
        self.ievades_lauks.bind("<Return>", lambda _event: self.apstradat_ievadi())

        pogu_ramis = tk.Frame(logs, bg="#F2F4F8")
        pogu_ramis.pack(pady=8)

        tk.Button(
            pogu_ramis,
            text="Apstiprināt",
            font=("Arial", 10, "bold"),
            bg="#1E293B",
            fg="#FFFFFF",
            width=12,
            command=self.apstradat_ievadi,
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            pogu_ramis,
            text="Notīrīt",
            font=("Arial", 10),
            bg="#E2E8F0",
            fg="#1E293B",
            width=12,
            command=self.notirit,
        ).grid(row=0, column=1, padx=5)

        self.rezultats_label = tk.Label(
            logs,
            text="",
            font=("Arial", 10, "bold"),
            bg="#F2F4F8",
            fg="#1565C0",
            wraplength=380,
            justify="center",
        )
        self.rezultats_label.pack(pady=10)

    def apstradat_ievadi(self):
        teksts = self.ievades_lauks.get().strip()
        if not teksts:
            self.rezultats_label.config(
                text="Lūdzu, ievadi tekstu!",
                fg="#C62828",
            )
            return

        self.rezultats_label.config(
            text=f"Sveiks, {teksts}! Garums: {len(teksts)} simboli.",
            fg="#2E7D32",
        )

    def notirit(self):
        self.ievades_lauks.delete(0, tk.END)
        self.rezultats_label.config(text="")
        self.ievades_lauks.focus()


if __name__ == "__main__":
    galvenais_logs = tk.Tk()
    app = EntryPiemers(galvenais_logs)
    galvenais_logs.mainloop()