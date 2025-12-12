# CaesarShield: Classical Encryption Tool 🛡️

CaesarShield is a Python-based implementation of the Caesar Cipher, one of the simplest and most widely known encryption techniques. It allows users to encrypt and decrypt text by shifting the alphabet by a specified integer.

## 🧮 How It Works

The algorithm uses modular arithmetic to shift characters:
- **Input:** "ABC", **Shift:** 1
- **Output:** "BCD"

It preserves the case of letters (A -> B, a -> b) and ignores punctuation/spaces.

## 🚀 Features

- **Dual Modes:** Supports both Command Line Arguments (for scripts) and Interactive Mode (user prompts).
- **Smart Wrapping:** Correctly wraps from 'z' back to 'a' using modulo operators.
- **Character Safety:** Preserves numbers, symbols, and whitespace.

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yourusername/CaesarShield.git](https://github.com/yourusername/CaesarShield.git)
   cd CaesarShield
   ```
2. **Run the tool:**

```Bash
python caesar_shield.py
```

---

## 💻 Usage
Interactive Mode
Simply run the script without arguments:

```Bash

python caesar_shield.py
```
Follow the on-screen prompts to enter your text and shift key.

CLI Mode (One-line command)
Encrypting:
```Bash
python caesar_shield.py --message "Hello World" --shift 3
# Output: Khoor Zruog
```
Decrypting:
```Bash
python caesar_shield.py --message "Khoor Zruog" --shift 3 --decrypt
# Output: Hello World
```

---

## ⚠️ Security Note
The Caesar Cipher is a substitution cipher that offers very low security. It is vulnerable to:

Brute Force: There are only 25 possible keys.

Frequency Analysis: Common letters (like 'E' or 'A') will appear most frequently in the ciphertext, revealing the shift pattern.

This tool is intended for educational purposes only.

---

## 📜 License
[MIT License](LICENSE)
