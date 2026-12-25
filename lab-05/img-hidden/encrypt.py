import sys
import struct
import zlib
from pathlib import Path
from PIL import Image

# Header: 4-byte identifier, 4-byte payload length, 4-byte CRC32.
MAGIC = b"LSB1"
HEADER = struct.Struct(">4sII")


def encode_image(image_path, message):
    source = Path(image_path)
    with Image.open(source) as original:
        img = original.convert("RGB")

    payload = message.encode("utf-8")
    packet = HEADER.pack(MAGIC, len(payload), zlib.crc32(payload)) + payload
    if len(packet) * 8 > img.width * img.height * 3:
        raise ValueError("Message too long for this image.")

    # Each RGB channel stores one bit in its least significant bit.
    pixels = bytearray(img.tobytes())
    for index in range(len(packet) * 8):
        bit = (packet[index // 8] >> (7 - index % 8)) & 1
        pixels[index] = (pixels[index] & 0xFE) | bit

    encoded = Image.frombytes("RGB", img.size, bytes(pixels))
    output = source.resolve().with_name("encoded_image.png")
    if source.resolve() == output:
        raise ValueError("Use an original image, not encoded_image.png.")
    # PNG keeps all LSBs unchanged; JPEG compression does not.
    encoded.save(output, format="PNG")
    print("Steganography complete. Encoded image saved as", output)
    return output


def main():
    if len(sys.argv) != 3:
        print('Usage: python encrypt.py <image_path> "<message>"')
        return 1
    try:
        encode_image(sys.argv[1], sys.argv[2])
    except (OSError, ValueError, struct.error) as error:
        print("Error:", error)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
