<div align="center">

![Skyriekyuo Console Automation Lab](assets/profile_banner.gif)

# Sunset & Aqua Blue Console Automation Ecosystem

**PowerShell 7** • **Python 3 + Pillow** • **Retro & Modern Hardware Automation**

**[Launch Central Web Portal](https://skyriekyuo.github.io/skyriekyuo/)** • **[Download Windows Desktop GUI App (.exe)](https://github.com/skyriekyuo/skyriekyuo/releases/latest/download/Console_Suite_Launcher.exe)** • **[Download Python Launcher (.py)](https://githubusercontent.com/skyriekyuo/skyriekyuo/main/Console_Suite_Launcher.py)**

</div>

---

## Complete 7-Suite Console Ecosystem

| Console Family | Repository | Live Web Simulator | What It Automates |
| :--- | :--- | :--- | :--- |
| **Nintendo 3DS & 2DS *(All 6 Models)*** | [AquaBlue-3DS-Suite-OR-ANY-MODEL](https://github.com/skyriekyuo/AquaBlue-3DS-Suite-OR-ANY-MODEL) | [Launch Simulator] (https://skyriekyuo.github.io/AquaBlue-3DS-Suite-OR-ANY-MODEL/) | 256 GB FAT32 builder, BGR888 splashes, 1:1 GBA borders, 51+ badges & GM9 failsafes |
| **PlayStation Portable *(1000–3000, Go, Street)*** | [PSP-Sunset-Aqua-Suite](https://github.com/skyriekyuo/PSP-Sunset-Aqua-Suite) | [Launch Simulator](https://skyriekyuo.github.io/PSP-Sunset-Aqua-Suite/) | ARK-4 cIPL layout, CWCheat plugins, Categories Lite & 480x272 XMB wallpapers |
| **Nintendo Switch *(V1, V2, Lite, OLED)*** | [Switch-Sunset-Aqua-Suite](https://github.com/skyriekyuo/Switch-Sunset-Aqua-Suite) | [Launch Simulator](https://skyriekyuo.github.io/Switch-Sunset-Aqua-Suite/) | Hekate + Atmosphere emuMMC isolation, DNS MITM & 1280x720 boot logos |
| **PlayStation Vita & PS TV *(OLED, Slim, VTE)*** | [PSVita-Sunset-Aqua-Suite](https://github.com/skyriekyuo/PSVita-Sunset-Aqua-Suite) | [Launch Simulator](https://skyriekyuo.github.io/PSVita-Sunset-Aqua-Suite/) | HENkaku Enso, SD2Vita, Adrenaline PSP/PS1, VitaCheat & 960x544 wallpapers |
| **Universal Handhelds *(Steam Deck, Ally, Miyoo)*** | [Universal-Retro-Modern-Suite](https://github.com/skyriekyuo/Universal-Retro-Modern-Suite) | [Launch Simulator](https://skyriekyuo.github.io/Universal-Retro-Modern-Suite/) | 19-system Roms/BIOS builder for OnionOS, muOS, EmuDeck & ES-DE |
| **Home Consoles *(GameCube, Wii/U, PS2–5, Xbox)*** | [Home-Console-Sunset-Aqua-Suite](https://github.com/skyriekyuo/Home-Console-Sunset-Aqua-Suite) | [Launch Simulator](https://skyriekyuo.github.io/Home-Console-Sunset-Aqua-Suite/) | 12 console builders: Swiss, Aroma, OPL, Evilnat, GoldHEN, Dev Mode & GDEMU |
| **Classic ODEs & Flashcarts *(DSi, PS1, Saturn)*** | [Classic-ODE-Flashcart-Suite](https://github.com/skyriekyuo/Classic-ODE-Flashcart-Suite) | [Launch Simulator](https://skyriekyuo.github.io/Classic-ODE-Flashcart-Suite/) | Unlaunch, xStation, Saroo, EverDrive & EZ-Flash SD builders |

---

## Live GitHub Analytics & Contribution Graph

<div align="center">

<img src="https://github-readme-stats.vercel.app/api?username=skyriekyuo&show_icons=true&bg_color=120624&title_color=FF9E00&text_color=FFE8A3&icon_color=00D4E8&border_color=FF9E00" alt="GitHub Stats" height="170" /> <img src="https://github-readme-stats.vercel.app/api?username=skyriekyuo&show_icons=true&bg_color=120624&title_color=FF9E00&text_color=FFE8A3&icon_color=00D4E8&border_color=FF9E00" alt="Top Languages" height="170" />

<img src="https://github-readme-stats.vercel.app/api?username=skyriekyuo&show_icons=true&bg_color=120624&title_color=FF9E00&text_color=FFE8A3&icon_color=00D4E8&border_color=FF9E00" alt="Contribution Activity Graph" />

</div>

---

## Key Highlights Across All Suites
- **Hands-Free First-Time Setup:** Every repository includes `scripts/setup_env.ps1` and `SETUP_WINDOWS_TOOLS.md` to configure PowerShell, Python 3, and Pillow automatically.
- **Switchable Sunset & Aqua Blue Aesthetic:** Every live GitHub Pages site features an interactive Sunset & Aqua Blue simulator.
- **Automated Pre-Push Guardrails:** Every repository enforces local `.git/hooks/pre-push` screening and `SECURITY.md` compliance.



## Universal Zero-Data, Zero-Admin Console Streaming
See [ZERO_DATA_TRANSFER_METHODS.md](ZERO_DATA_TRANSFER_METHODS.md) and run `ZeroData-Universal-Streamer.ps1` (global alias `stream`) to deduplicate files by SHA-256 and stream them over an offline hotspot without Admin rights.







## Wireless Over-The-Air (OTA) Firmware & Homebrew Updates (`update`)
Update custom firmware and core receiver apps wirelessly over your local Wi-Fi or 2.4 GHz Windows Mobile Hotspot **without removing SD cards** and **without affecting installed games, saves, or themes**:

1. **Open the FTP receiver on your console:**
   - **Nintendo 3DS / 2DS:** Launch **ftpd** (port `5000`).
   - **Nintendo Switch:** Open **DBI** -> **Run FTP server** (port `6000`).
   - **PS Vita:** Open **VitaShell** and press **Select** (port `1337`).
2. **Run `update` in PowerShell:**
   ```powershell
   update                 # Auto-detects any active console on your hotspot/LAN and updates CFW
   update -Console 3DS    # Targets Nintendo 3DS (updates Luma3DS boot.firm & boot.3dsx)
   update -Console Switch # Targets Nintendo Switch (updates Atmosphere)
   update -Console Vita   # Targets PS Vita (stages latest VitaShell.vpk)
   ```
3. **Reboot the console:** Your games, save data, and Home Menu layout remain 100% untouched.

## High-Speed PC-Side Batch Loading (`fastload` — ~30–100+ MB/s)
Bypass slow handheld Wi-Fi chips for large game libraries by running `fastload` with your console's SD card or USB drive connected to your PC:
- **Nintendo 3DS / 2DS (`fastload -Platform 3DS`):** Uses `custom-install` on your PC CPU (~30 MB/s) + **3DSBank** (bypassing the 300-title Home Menu cap), followed by a 3-second `custom-install-finalize` run on the 3DS.
- **Nintendo Switch (`fastload -Platform Switch`):** Deduplicates and batch-stages `.nsp` / `.nsz` / `.xci` files for DBI.
- **Xbox Series X|S (`fastload -Platform Xbox`):** Unlocks external USB 3.1 NVMe SSDs via `icacls` (`S-1-15-2-1`) and stages ROMs/ISOs at full USB speed.
- **PS5 / PS4 / Vita / PSP / Retro (`fastload -Platform PlayStation` / `VitaPSP` / `RetroSD`):** Auto-formats and populates `packages/`, `vpk/`, `ISO/`, `DVD/`, `wbfs/`, and `Roms/`.
