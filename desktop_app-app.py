import customtkinter as ctk
from backend.database import session
from backend.models import Machine, Client, Production
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("MineOps Manager")
app.geometry("1100x600")

tabs = ctk.CTkTabview(app)
tabs.pack(fill="both", expand=True)

tab_prod = tabs.add("Production")
tab_mach = tabs.add("Machines")
tab_cli = tabs.add("Clients")

# ===== PRODUCTION =====
e_t = ctk.CTkEntry(tab_prod, placeholder_text="Tonnage")
e_c = ctk.CTkEntry(tab_prod, placeholder_text="Carburant (L)")
e_co = ctk.CTkEntry(tab_prod, placeholder_text="Coût")
e_t.pack(pady=5)
e_c.pack(pady=5)
e_co.pack(pady=5)

def save_prod():
    p = Production(
        date=datetime.now().strftime("%Y-%m-%d"),
        tonnage=float(e_t.get()),
        carburant=float(e_c.get()),
        cout=float(e_co.get())
    )
    session.add(p)
    session.commit()

ctk.CTkButton(tab_prod, text="Enregistrer production", command=save_prod).pack(pady=10)

# ===== MACHINES =====
e_m = ctk.CTkEntry(tab_mach, placeholder_text="Nom machine")
e_conso = ctk.CTkEntry(tab_mach, placeholder_text="Conso horaire")
e_m.pack(pady=5)
e_conso.pack(pady=5)

def add_machine():
    m = Machine(nom=e_m.get(), etat="Opérationnelle", conso_horaire=float(e_conso.get()))
    session.add(m)
    session.commit()

ctk.CTkButton(tab_mach, text="Ajouter machine", command=add_machine).pack(pady=10)

# ===== CLIENTS =====
e_cl = ctk.CTkEntry(tab_cli, placeholder_text="Client")
e_site = ctk.CTkEntry(tab_cli, placeholder_text="Site")
e_cl.pack(pady=5)
e_site.pack(pady=5)

def add_client():
    c = Client(nom=e_cl.get(), site=e_site.get())
    session.add(c)
    session.commit()

ctk.CTkButton(tab_cli, text="Ajouter client", command=add_client).pack(pady=10)

app.mainloop()
