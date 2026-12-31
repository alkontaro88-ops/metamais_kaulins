import tkinter as tk


class CanvasPiemers:
    def __init__(self, logs):
        self.logs = logs
        self.logs.title("Darbs ar tk.Canvas")
        self.logs.geometry("450x390")
        self.logs.resizable(False, False)
        self.logs.configure(bg="#F2F4F8")

        tk.Label(
            logs,
            text="CANVAS PIEMĒRS (FIGŪRAS UN ZĪMĒŠANA)",
            font=("Arial", 12, "bold"),
            bg="#F2F4F8",
            fg="#1E293B",
        ).pack(pady=(12, 6))

        self.canvas = tk.Canvas(
            logs,
            width=390,
            height=250,
            bg="#FFFFFF",
            bd=2,
            relief="groove",
        )
        self.canvas.pack(pady=6)

        self.ieprieksejais_x = None
        self.ieprieksejais_y = None
        self._pievienot_sakuma_figuras()

        self.canvas.bind("<ButtonPress-1>", self.sakt_zimesanu)
        self.canvas.bind("<B1-Motion>", self.zimet)
        self.canvas.bind("<ButtonRelease-1>", self.beigt_zimesanu)

        pogu_ramis = tk.Frame(logs, bg="#F2F4F8")
        pogu_ramis.pack(pady=8)

        tk.Button(
            pogu_ramis,
            text="Pievienot apli",
            font=("Arial", 10, "bold"),
            bg="#1E293B",
            fg="#FFFFFF",
            width=14,
            command=self.pievienot_apli,
        ).grid(row=0, column=0, padx=6)

        tk.Button(
            pogu_ramis,
            text="Notīrīt audeklu",
            font=("Arial", 10),
            bg="#E2E8F0",
            fg="#1E293B",
            width=14,
            command=self.notirit,
        ).grid(row=0, column=1, padx=6)

    def _pievienot_sakuma_figuras(self):
        self.canvas.create_rectangle(30, 35, 145, 115, fill="#4A90E2", outline="#1E293B", width=2)
        self.canvas.create_oval(180, 35, 270, 125, fill="#2E7D32", outline="#1B5E20", width=2)
        self.canvas.create_line(30, 165, 360, 165, fill="#C62828", width=3)
        self.canvas.create_text(
            195,
            200,
            text="Velc ar peli, lai zīmētu brīvi",
            font=("Arial", 10),
            fill="#475569",
        )

    def sakt_zimesanu(self, event):
        self.ieprieksejais_x = event.x
        self.ieprieksejais_y = event.y

    def zimet(self, event):
        if self.ieprieksejais_x is not None and self.ieprieksejais_y is not None:
            self.canvas.create_line(
                self.ieprieksejais_x,
                self.ieprieksejais_y,
                event.x,
                event.y,
                fill="#1565C0",
                width=2,
                capstyle=tk.ROUND,
            )
        self.ieprieksejais_x = event.x
        self.ieprieksejais_y = event.y

    def beigt_zimesanu(self, _event):
        self.ieprieksejais_x = None
        self.ieprieksejais_y = None

    def pievienot_apli(self):
        self.canvas.create_oval(300, 40, 360, 100, fill="#F59E0B", outline="#B45309", width=2)

    def notirit(self):
        self.canvas.delete("all")
        self.ieprieksejais_x = None
        self.ieprieksejais_y = None
        self._pievienot_sakuma_figuras()


if __name__ == "__main__":
    galvenais_logs = tk.Tk()
    app = CanvasPiemers(galvenais_logs)
    galvenais_logs.mainloop()