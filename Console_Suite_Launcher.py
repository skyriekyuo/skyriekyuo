import os, subprocess, tkinter as tk
from tkinter import ttk, messagebox

SUITES = {
    "Nintendo 3DS & 2DS (All 6 Models)": ("AquaBlue-3DS-Suite", "deploy_3ds.ps1", []),
    "PlayStation Portable (1000-3000 / Go / Street)": ("PSP-Sunset-Aqua-Suite", "deploy_psp.ps1", []),
    "Nintendo Switch (V1 / V2 / Lite / OLED)": ("Switch-Sunset-Aqua-Suite", "deploy_switch.ps1", []),
    "PlayStation Vita & PS TV (OLED / Slim / VTE)": ("PSVita-Sunset-Aqua-Suite", "deploy_vita.ps1", []),
    "Universal Handhelds (Steam Deck / Ally / OnionOS)": ("Universal-Retro-Modern-Suite", "deploy_universal.ps1", ["-TargetDrive"]),
    "Home Consoles: GameCube (Swiss / PicoBoot)": ("Home-Console-Sunset-Aqua-Suite", "deploy_home_console.ps1", ["-Console", "gamecube", "-Drive"]),
    "Home Consoles: Wii / Wii U (Aroma)": ("Home-Console-Sunset-Aqua-Suite", "deploy_home_console.ps1", ["-Console", "wiiu", "-Drive"]),
    "Home Consoles: PS2 / PS3 / PS4 / PS5": ("Home-Console-Sunset-Aqua-Suite", "deploy_home_console.ps1", ["-Console", "ps4", "-Drive"]),
    "Home Consoles: Xbox / 360 / One / Series X|S": ("Home-Console-Sunset-Aqua-Suite", "deploy_home_console.ps1", ["-Console", "xboxone", "-Drive"]),
    "Classic ODEs & Flashcarts (DSi / xStation / Saroo)": ("Classic-ODE-Flashcart-Suite", "deploy_classic_ode.ps1", ["-Target", "dsi", "-Drive"])
}

def get_drives(): return [f"{d}:" for d in "DEFGHIJKLMNOPQRSTUVWXYZ" if os.path.exists(f"{d}:\\")]

def set_theme(mode):
    if mode == "aqua":
        root.configure(bg="#08141A"); lbl_t.configure(bg="#08141A", fg="#7CF7FF"); lbl_s.configure(bg="#08141A", fg="#00D4E8")
        prev.configure(bg="#008B9E", highlightbackground="#00D4E8"); prev.itemconfig(ptxt, text=f"AQUA BLUE PREVIEW\n{combo_sys.get()}", fill="#08141A")
    else:
        root.configure(bg="#1A0933"); lbl_t.configure(bg="#1A0933", fg="#FFE8A3"); lbl_s.configure(bg="#1A0933", fg="#FF9E00")
        prev.configure(bg="#FF6B35", highlightbackground="#FF9E00"); prev.itemconfig(ptxt, text=f"SUNSET EDITION PREVIEW\n{combo_sys.get()}", fill="#1A0933")

def run_deploy():
    repo, script, extra = SUITES[combo_sys.get()]; drv = combo_drv.get()
    sp = os.path.join(os.path.expanduser("~"), "Desktop", repo, "scripts", script)
    if not os.path.exists(sp): messagebox.showerror("Missing Script", f"Could not find {sp}"); return
    subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", sp] + (extra + [drv] if extra else []))
    messagebox.showinfo("Done", f"Finished deploying {combo_sys.get()} to {drv}!")

root = tk.Tk(); root.title("Sunset & Aqua Console Suite Launcher"); root.geometry("540x430"); root.configure(bg="#1A0933")
lbl_t = tk.Label(root, text="SUNSET & AQUA CONSOLE SUITE", font=("Segoe UI", 14, "bold"), bg="#1A0933", fg="#FFE8A3"); lbl_t.pack(pady=(16, 2))
lbl_s = tk.Label(root, text="Select console, preview theme & deploy to SD/USB:", font=("Segoe UI", 10), bg="#1A0933", fg="#FF9E00"); lbl_s.pack(pady=(0, 10))
bf = tk.Frame(root, bg="#1A0933"); bf.pack(pady=4)
tk.Button(bf, text="Sunset Theme", bg="#FF6B35", fg="#1A0933", font=("Segoe UI", 9, "bold"), command=lambda: set_theme("sun")).pack(side="left", padx=6)
tk.Button(bf, text="Aqua Blue Theme", bg="#00D4E8", fg="#08141A", font=("Segoe UI", 9, "bold"), command=lambda: set_theme("aqua")).pack(side="left", padx=6)
combo_sys = ttk.Combobox(root, values=list(SUITES.keys()), width=54, state="readonly"); combo_sys.current(0); combo_sys.pack(pady=8)
combo_sys.bind("<<ComboboxSelected>>", lambda e: set_theme("sun" if root.cget("bg")=="#1A0933" else "aqua"))
combo_drv = ttk.Combobox(root, values=get_drives() or ["D:"], width=15, state="readonly"); combo_drv.current(0); combo_drv.pack(pady=4)
prev = tk.Canvas(root, width=380, height=110, bg="#FF6B35", highlightthickness=3, highlightbackground="#FF9E00"); prev.pack(pady=10)
ptxt = prev.create_text(190, 55, text="SUNSET EDITION PREVIEW\\nNintendo 3DS & 2DS (All 6 Models)", font=("Consolas", 10, "bold"), fill="#1A0933", justify="center")
tk.Button(root, text="DEPLOY TO DRIVE", font=("Segoe UI", 11, "bold"), bg="#FFE8A3", fg="#1A0933", padx=22, pady=8, command=run_deploy).pack(pady=10)
root.mainloop()
