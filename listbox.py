import tkinter as tk
from tkinter import ttk


class ListboxComboboxPiemers:
    def __init__(self, logs):
        self.logs = logs
        self.logs.title("Listbox un Combobox")
        self.logs.geometry("440x340")
        self.logs.resizable(False, False)
        self.logs.configure(bg="#F2F4F8")

        tk.Label(
            logs,
            text="LISTBOX UN COMBOBOX PIEMĒRS",
            font=("Arial", 13, "bold"),
            bg="#F2F4F8",
            fg="#1E293B",
        ).pack(pady=(14, 8))

        tk.Label(
            logs,
            text="Izvēlies kategoriju (Combobox):",
            font=("Arial", 10),
            bg="#F2F4F8",
            fg="#333333",
        ).pack()

        self.kategorija_var = tk.StringVar()
        self.combobox = ttk.Combobox(
            logs,
            textvariable=self.kategorija_var,
            values=["Python", "Tkinter", "GitHub"],
            state="readonly",
            width=26,
        )
        self.combobox.current(0)
        self.combobox.pack(pady=(4, 10))

        tk.Label(
            logs,
            text="Izvēlies tēmu (Listbox):",
            font=("Arial", 10),
            bg="#F2F4F8",
            fg="#333333",
        ).pack()

        self.listbox = tk.Listbox(
            logs,
            height=5,
            width=30,
            font=("Arial", 10),
            bd=2,
            relief="groove",
            exportselection=False,
        )
        temas = [
            "Logu un izkārtojumu veidošana",
            "Notikumu apstrāde (command / bind)",
            "Datu validācija un kļūdu ziņojumi",
            "Dokumentācija Markdown (.md)",
            "Versiju kontrole ar Git",
        ]
        for tema in temas:
            self.listbox.insert(tk.END, tema)
        self.listbox.select_set(0)
        self.listbox.pack(pady=4)

        tk.Button(
            logs,
            text="Parādīt izvēli",
            font=("Arial", 10, "bold"),
            bg="#1E293B",
            fg="#FFFFFF",
            width=16,
            command=self.paradit_izveli,
        ).pack(pady=8)

        self.rezultats_label = tk.Label(
            logs,
            text="",
            font=("Arial", 10, "bold"),
            bg="#F2F4F8",
            fg="#1565C0",
            wraplength=400,
            justify="center",
        )
        self.rezultats_label.pack()

    def paradit_izveli(self):
        kategorija = self.kategorija_var.get()
        atlasitie_indeksi = self.listbox.curselection()
        tema = self.listbox.get(atlasitie_indeksi[0]) if atlasitie_indeksi else "Nav izvēlēts"
        self.rezultats_label.config(text=f"Kategorija: {kategorija} | Tēma: {tema}")


if __name__ == "__main__":
    galvenais_logs = tk.Tk()
    app = ListboxComboboxPiemers(galvenais_logs)
    galvenais_logs.mainloop()