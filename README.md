# QR Code Generator

A simple Python mini-project that generates a QR code from user-provided text or a URL and automatically opens the generated QR code.

---

## 📌 Description

The QR Code Generator takes text or a URL as input from the user and converts it into a QR code image using the `qrcode` Python library.

The generated QR code is saved as `qr_code.png` and automatically opened using the system's default image viewer.

This project was created as my first Python mini-project to practice Python fundamentals, external libraries, file handling, and Git/GitHub.

---

## 🛠️ Methodology

The project follows these steps:

1. Take text or a URL from the user.
2. Store the input in a Python variable.
3. Pass the input to the `qrcode` library.
4. Generate the QR code.
5. Save the generated QR code as a PNG image.
6. Automatically open the generated image.
7. Display a success message.

### Workflow

```text
User Input
    ↓
QR Code Generation
    ↓
Save as PNG
    ↓
Open Generated Image
    ↓
Display Success Message