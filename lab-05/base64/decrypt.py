import base64
from pathlib import Path

DATA_FILE = Path(__file__).resolve().with_name("data.txt")


def main():

    try:

        with open(DATA_FILE, "r", encoding="utf-8") as file:
            encoded_string = file.read().strip()

        decoded_bytes = base64.b64decode(
            encoded_string, validate=True
        )

        decoded_string = decoded_bytes.decode("utf-8")

        print("Chuỗi sau khi giải mã:", decoded_string)

    except Exception as e:

        print("Lỗi:", e)


if __name__ == "__main__":
    main()
