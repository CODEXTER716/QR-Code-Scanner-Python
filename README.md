<div align="center">

# QR Code Scanner

**A real-time QR Code Scanner built with Python, OpenCV, and Pyzbar**

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?style=flat-square&logo=opencv)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=flat-square)]()

</div>

---

##  Overview

QR Code Scanner is a lightweight Python application that lets you scan QR codes in real time using your webcam or from static image files. Detected URLs are automatically opened in your browser or copied to your clipboard — no external apps needed.

---

##  Features

| Feature | Description |
|---|---|
|  **Webcam Scanning** | Live QR code detection via webcam feed |
|  **Image File Scanning** | Scan QR codes from `.png`, `.jpg`, and other image formats |
|  **Auto-open URLs** | Instantly open detected URLs in your default browser |
|  **Clipboard Copy** | Copy detected content directly to clipboard |

---

##  Tech Stack

- **[Python 3.7+](https://www.python.org/)** — Core language
- **[OpenCV](https://opencv.org/)** — Webcam capture & image processing
- **[Pyzbar](https://github.com/NaturalHistoryMuseum/pyzbar)** — QR code & barcode decoding

---

##  Getting Started

### Prerequisites

Make sure you have Python 3.7 or higher installed. You can check with:

```bash
python --version
```

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/qr-code-scanner.git
   cd qr-code-scanner
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

> **Linux users:** You may need to install `zbar` system library first:
> ```bash
> sudo apt-get install libzbar0
> ```

---

##  Usage

### Interactive menu (default)

```bash
python qr_scanner.py
```

Presents a menu with two options:
1. **Webcam** — live scanning, press `Q` to quit
2. **Browse image** — opens a native file picker (JPG, JPEG, PNG, BMP, WebP, TIFF)

### CLI flags (skip the menu)

```bash
# Webcam directly
python qr_scanner.py --webcam

# Pass an image path directly — no file picker
python qr_scanner.py --image path/to/qr.png

# Custom webcam index and cooldown
python qr_scanner.py --webcam --camera 1 --cooldown 5
```

---

## Project Structure

```
qr-code-scanner/
├── qr_scanner.py       # Main scanner script
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── samples/            # Sample QR code images (optional)
```

---

## Dependencies

```
opencv-python
pyzbar
pyperclip
```

---

## Troubleshooting

**Webcam not detected?**
Make sure no other application is using the camera and that your webcam drivers are up to date.

**`ImportError: Unable to find zbar shared library`**
Install the `zbar` system dependency (see Linux note in Installation).

**Clipboard not working on Linux?**
Install `xclip` or `xsel`:
```bash
sudo apt-get install xclip
```

---

## Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a pull request

---

## License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">
Made with passion using Python
</div>
