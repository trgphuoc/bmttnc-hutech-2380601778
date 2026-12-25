import sys
import zlib
from PIL import Image
from encrypt import MAGIC, HEADER


def read_bytes(pixels, start, count):
    output = bytearray()
    for i in range(count):
        value = 0
        for bit in pixels[start + i * 8:start + (i + 1) * 8]:
            value = (value << 1) | (bit & 1)
        output.append(value)
    return bytes(output)


def decode_image(encoded_image_path):
    with Image.open(encoded_image_path) as original:
        img = original.convert("RGB")
    pixels = img.tobytes()

    header_bits = HEADER.size * 8
    if len(pixels) < header_bits:
        raise ValueError("No valid hidden message found.")
    magic, size, checksum = HEADER.unpack(read_bytes(pixels, 0, HEADER.size))
    if magic != MAGIC or size * 8 > len(pixels) - header_bits:
        raise ValueError("No valid hidden message found.")

    payload = read_bytes(pixels, header_bits, size)
    if zlib.crc32(payload) != checksum:
        raise ValueError("Hidden message is corrupted.")
    return payload.decode("utf-8")


def main():
    if len(sys.argv) != 2:
        print("Usage: python decrypt.py <encoded_image_path>")
        return 1
    try:
        print("Decoded message:", decode_image(sys.argv[1]))
    except (OSError, ValueError) as error:
        print("Error:", error)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
