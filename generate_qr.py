"""Generate a QR code image from text or a URL.

Usage: python generate_qr.py "https://example.com" [-o qr.png]
"""
import argparse

import qrcode


def make_qr(data: str, output: str = "qr.png") -> str:
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(output)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a QR code PNG.")
    parser.add_argument("data", help="Text or URL to encode")
    parser.add_argument("-o", "--output", default="qr.png", help="Output file")
    args = parser.parse_args()
    print(f"Saved {make_qr(args.data, args.output)}")
