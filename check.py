import tkinter as tk


class CheckRadioPiemers:
    def __init__(self, logs):
        self.logs = logs
        self.logs.title("Checkbutton un Radiobutton")
        self.logs.geometry("430x350")
        self.logs.resizable(False, False)
        self.logs.configure(bg="#F2F4F8")

        tk.Label(
            logs,
            text="CHECKBUTTON UN RADIOBUTTON PIEMĒRS",
            font=("Arial", 13, "bold"),
            bg="#F2F4F8",
            fg="#1E293B",
        ).pack(pady=(14, 8))

        radio_ramis = tk.LabelFrame(
            logs,
            text="Izvēlies režīmu (Radiobutton)",
            font=("Arial", 10, "bold"),
            bg="#F2F4F8",
            fg="#1E293B",
            padx=12,
            pady=8,
        )
        radio_ramis.pack(padx=25, pady=6, fill="x")

        self.rezims_var = tk.StringVar(value="Mācības")
        for rezims in ["Mācības", "Prakse", "Pārbaude"]:
            tk.Radiobutton(
                radio_ramis,
                text=rezims,
                variable=self.rezims_var,
                value=rezims,
                font=("Arial", 10),
                bg="#F2F4F8",
            ).pack(anchor="w")

        check_ramis = tk.LabelFrame(
            logs,
            text="Papildu iespējas (Checkbutton)",
            font=("Arial", 10, "bold"),
            bg="#F2F4F8",
            fg="#1E293B",
            padx=12,
            pady=8,
        )
        check_ramis.pack(padx=25, pady=6, fill="x")

        self.komentari_var = tk.BooleanVar(value=True)
        self.testi_var = tk.BooleanVar(value=False)

        tk.Checkbutton(
            check_ramis,
            text="Pievienot komentārus kodā",
            variable=self.komentari_var,
            font=("Arial", 10),
            bg="#F2F4F8",
        ).pack(anchor="w")

        tk.Checkbutton(
            check_ramis,
            text="Pārbaudīt ar testa gadījumiem",
            variable=self.testi_var,
            font=("Arial", 10),
            bg="#F2F4F8",
        ).pack(anchor="w")

        tk.Button(
            logs,
            text="Apstiprināt iestatījumus",
            font=("Arial", 10, "bold"),
            bg="#1E293B",
            fg="#FFFFFF",
            width=22,
            command=self.apstiprinat,
        ).pack(pady=10)

        self.rezultats_label = tk.Label(
            logs,
            text="",
            font=("Arial", 10, "bold"),
            bg="#F2F4F8",
            fg="#2E7D32",
            wraplength=390,
            justify="center",
        )
        self.rezultats_label.pack()

    def apstiprinat(self):
        rezims = self.rezims_var.get()
        atzimes = []
        if self.komentari_var.get():
            atzimes.append("komentāri")
        if self.testi_var.get():
            atzimes.append("testi")
        atzimes_teksts = ", ".join(atzimes) if atzimes else "nav izvēlēts"
        self.rezultats_label.config(
            text=f"Režīms: {rezims} | Opcijas: {atzimes_teksts}"
        )


if __name__ == "__main__":
    galvenais_logs = tk.Tk()
    app = CheckRadioPiemers(galvenais_logs)
    galvenais_logs.mainloop()