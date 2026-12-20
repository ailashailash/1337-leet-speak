<div align="center">

# 1337 LEET SPEAK
### AILASH • Premium Hacker & Gaming Terminal Toolkit

**Offline English ⇄ Leet translator, alphabet reference, gamer-tag generator, secure password forge and password strength checker.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Kali%20%7C%20Linux%20%7C%20Termux-00A86B?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-00C853?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

</div>

---

## Screenshots

> The images below are terminal-style preview mockups of the interface and feature output.

| Main menu | Password strength checker |
|---|---|
| ![Main menu preview](screenshots/main-menu.png) | ![Strength checker preview](screenshots/password-checker.png) |

| Password forge | Leet translator |
|---|---|
| ![Password forge preview](screenshots/password-forge.png) | ![Translator preview](screenshots/translator.png) |

---

## Features

- **English → Leet** and **Leet → English** translation.
- Three translation profiles: Classic, Advanced and Extreme.
- Full A–Z Leet alphabet reference and 0–9 number reference.
- Random gamer tag / hacker alias generator.
- Matrix-style terminal animation and animated startup screen.
- **Secure Password Forge:** mixes a user-provided word with cryptographically secure random characters; guarantees uppercase, lowercase, digit and symbol characters.
- **Password Strength Checker:** offline heuristic checks for length, character variety, repeated characters, common patterns and familiar words.
- Hidden password input in the strength checker.
- Optional clipboard copy using `xclip`, `xsel` or `wl-copy` when available.
- Runs locally; no API key and no Python third-party packages required.

## Requirements

- Python 3.8 or newer (Python 3 recommended).
- A terminal that supports ANSI escape sequences for colors and animations.
- Optional clipboard utility:
  - X11: `xclip` or `xsel`
  - Wayland: `wl-clipboard`

## Install and run

### Kali Linux

```bash
sudo apt update
sudo apt install -y git python3

git clone https://github.com/ailashailash/1337-leet-speak.git
cd 1337-leet-speak
chmod +x leet_cli.py
python3 leet_cli.py
```

### Debian / Ubuntu / other Linux

```bash
sudo apt update
sudo apt install -y git python3

git clone https://github.com/ailashailash/1337-leet-speak.git
cd 1337-leet-speak
chmod +x leet_cli.py
python3 leet_cli.py
```

### Android Termux

Install **Termux from F-Droid or the official Termux GitHub releases**. Then run:

```bash
pkg update && pkg upgrade -y
pkg install -y git python

git clone https://github.com/ailashailash/1337-leet-speak.git
cd 1337-leet-speak
python leet_cli.py
```

Termux does not need `chmod` when launched with `python`. Some terminal fonts may not display every Unicode symbol identically; use a compatible monospace font and enable extra keys if desired.

> Replace the repository URL above if you choose a different GitHub username or repository name. The commands will work after the repository has been created and made public (or you have access to it).

## Usage

Start the interactive menu:

```bash
python3 leet_cli.py
```

Skip the startup animation:

```bash
python3 leet_cli.py --no-animation
```

Encode text (Classic by default):

```bash
python3 leet_cli.py --encode "HELLO AILASH"
python3 leet_cli.py --encode "HELLO AILASH" --level advanced
python3 leet_cli.py --encode "HELLO AILASH" --level extreme
```

Decode Classic Leet:

```bash
python3 leet_cli.py --decode "|-|"  # H
```

Generate a password based on a chosen word (12–128 characters):

```bash
python3 leet_cli.py --password "MY-WORD" --length 24
```

The interactive menu also contains the password strength checker. It asks for the password with hidden terminal input.

## Menu guide

| Menu | Tool |
|---|---|
| `01` | English → Leet |
| `02` | Leet → English |
| `03` | Full alphabet database (A–Z / 0–9) |
| `04` | Gamer tag / hacker alias generator |
| `05` | Matrix rain animation |
| `06` | Engine / system information |
| `07` | Secure password forge |
| `08` | Password strength checker |
| `00` | Exit |

## Password security notes

- The password generator uses Python's `secrets` module for random characters.
- A password containing a personal or memorable word may be easier to guess than a fully random password of equal length. For the strongest result, use a password manager to generate and store a unique random password.
- The strength checker is a **local heuristic**, not a formal security audit. Its entropy estimate is approximate and it does not check breached-password databases.
- Passwords entered into the checker are not intentionally saved or transmitted by this program. Avoid sharing screenshots that reveal real passwords.
- Use a unique password for every account and enable multi-factor authentication (MFA).

## Troubleshooting

**Colors or animation look strange**

Use a modern ANSI-compatible terminal. Try `python3 leet_cli.py --no-animation` if terminal rendering is limited.

**Clipboard copy does not work**

Install the utility matching your desktop session:

```bash
sudo apt install -y xclip      # X11
sudo apt install -y xsel       # Alternative X11
sudo apt install -y wl-clipboard  # Wayland
```

**Python command not found**

Use `python3` on Linux/Kali or install Python with `pkg install python` in Termux.

## Project structure

```text
1337-leet-speak/
├── leet_cli.py
├── README.md
├── LICENSE
└── screenshots/
    ├── main-menu.png
    ├── password-checker.png
    ├── password-forge.png
    └── translator.png
```

## Contributing

Bug reports, feature suggestions and pull requests are welcome. Please do not include real passwords, API keys or other secrets in issues, commits or screenshots.

## License

MIT License. See [LICENSE](LICENSE).

---

<div align="center">

**Made for terminal enthusiasts by AILASH**  
`STAY 1337 • STAY SECURE`

</div>
