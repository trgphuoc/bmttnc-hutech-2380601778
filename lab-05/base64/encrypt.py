import base64
from pathlib import Path

DATA_FILE = Path(__file__).resolve().with_name("data.txt")


def main():

    input_string = input(
        "Nhập thông tin cần mã hóa: "
    )

    encoded_bytes = base64.b64encode(
        input_string.encode("utf-8")
    )

    encoded_string = encoded_bytes.decode("utf-8")

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        file.write(encoded_string)

    print("Đã mã hóa và ghi vào tệp data.txt")


if __name__ == "__main__":
    main()
