import argparse
import threading
import time
import webbrowser

import cv2
import pyperclip
import tkinter as tk
from tkinter import filedialog, messagebox
from pyzbar.pyzbar import decode

SUPPORTED_IMAGE_TYPES = [
    ("Image files", "*.jpg *.jpeg *.png *.bmp *.webp *.tiff *.tif"),
    ("JPEG",        "*.jpg *.jpeg"),
    ("PNG",         "*.png"),
    ("BMP",         "*.bmp"),
    ("WebP",        "*.webp"),
    ("TIFF",        "*.tiff *.tif"),
    ("All files",   "*.*"),
]


def pick_image_file() -> str | None:
    """Open a native file-picker dialog and return the chosen path, or None if cancelled."""
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)   # bring dialog to front
    path = filedialog.askopenfilename(
        title="Select a QR Code image",
        filetypes=SUPPORTED_IMAGE_TYPES,
    )
    root.destroy()
    return path or None


def draw_overlay(frame, obj, qr_data):
    """Draw bounding polygon and label on a frame."""
    points = obj.polygon
    pts = [(p.x, p.y) for p in points]
    for j in range(len(pts)):
        cv2.line(frame, pts[j], pts[(j + 1) % len(pts)], (255, 0, 0), 2)
    cv2.putText(
        frame, qr_data,
        (obj.rect.left, obj.rect.top - 10),
        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2
    )


def show_url_options(url):
    """Show a Tkinter popup offering to open or copy a detected URL."""
    def _run():
        root = tk.Tk()
        root.withdraw()
        response = messagebox.askquestion(
            "QR Code Detected",
            f"URL Detected:\n\n{url}\n\nOpen in browser?",
            icon="question"
        )
        if response == "yes":
            webbrowser.open(url)
        else:
            pyperclip.copy(url)
            messagebox.showinfo("Copied", "Link copied to clipboard!")
        root.destroy()

    # Run in a separate thread so the webcam loop isn't blocked
    threading.Thread(target=_run, daemon=True).start()


def handle_qr_data(qr_data):
    """Handle detected QR content: open URL popup or copy plain text."""
    if qr_data.startswith("http://") or qr_data.startswith("https://"):
        show_url_options(qr_data)
    else:
        pyperclip.copy(qr_data)
        print(f"  Plain text copied to clipboard: {qr_data}")


class QRScanner:
    def __init__(self, camera_index=0, cooldown_seconds=3):
        self.camera_index = camera_index
        self.cooldown_seconds = cooldown_seconds
        # Maps qr_data -> timestamp of last action to enforce cooldown
        self._last_seen: dict[str, float] = {}

    def _is_on_cooldown(self, qr_data: str) -> bool:
        last = self._last_seen.get(qr_data, 0)
        return (time.time() - last) < self.cooldown_seconds

    def _record(self, qr_data: str):
        self._last_seen[qr_data] = time.time()

    def scan_webcam(self):
        """Open webcam and scan for QR codes in real time. Press 'q' to quit."""
        cap = cv2.VideoCapture(self.camera_index)
        if not cap.isOpened():
            print(f"Error: Could not open camera at index {self.camera_index}.")
            return

        print(f"Scanning for QR codes (camera {self.camera_index}). Press 'q' to quit.")

        while True:
            ret, frame = cap.read()
            if not ret:
                print("Warning: Failed to read frame from camera.")
                break

            for obj in decode(frame):
                try:
                    qr_data = obj.data.decode("utf-8", errors="replace")
                except Exception:
                    continue

                draw_overlay(frame, obj, qr_data)

                if not self._is_on_cooldown(qr_data):
                    print(f"Detected {obj.type}: {qr_data}")
                    self._record(qr_data)
                    handle_qr_data(qr_data)

            cv2.imshow("QR Code Scanner (Webcam)", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()
        cv2.destroyAllWindows()

    def scan_image(self, image_path: str):
        """Decode QR codes from a static image file."""
        image = cv2.imread(image_path)
        if image is None:
            print(f"Error: Could not load image from '{image_path}'")
            return

        decoded_objects = decode(image)
        if not decoded_objects:
            print("No QR code found in the image.")
            return

        for obj in decoded_objects:
            try:
                qr_data = obj.data.decode("utf-8", errors="replace")
            except Exception:
                continue

            print(f"Detected {obj.type}: {qr_data}")
            draw_overlay(image, obj, qr_data)
            handle_qr_data(qr_data)

        cv2.imshow("QR Code Detection (Image)", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="QR Code Scanner — webcam or image file"
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--webcam", action="store_true",
        help="Scan using webcam (default if no flag given)"
    )
    group.add_argument(
        "--image", metavar="PATH",
        help="Path to an image file to scan"
    )
    parser.add_argument(
        "--camera", type=int, default=0, metavar="INDEX",
        help="Webcam device index (default: 0)"
    )
    parser.add_argument(
        "--cooldown", type=float, default=3.0, metavar="SECONDS",
        help="Seconds before the same QR code triggers again (default: 3)"
    )
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    scanner = QRScanner(camera_index=args.camera, cooldown_seconds=args.cooldown)

    if args.image:
        scanner.scan_image(args.image)
    elif args.webcam:
        scanner.scan_webcam()
    else:
        # Interactive menu when no flag is given
        print("QR Code Scanner")
        print("  1. Scan using Webcam")
        print("  2. Browse and scan an image file (JPG, PNG, ...)")
        choice = input("Choose an option (1 or 2): ").strip()

        if choice == "1":
            scanner.scan_webcam()
        elif choice == "2":
            image_path = pick_image_file()
            if image_path:
                scanner.scan_image(image_path)
            else:
                print("No file selected. Exiting.")
        else:
            print("Invalid choice. Run again and enter 1 or 2.")


if __name__ == "__main__":
    main()