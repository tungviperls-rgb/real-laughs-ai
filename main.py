import os

ENTRY = "At 2:13 a.m. I whispered, 'Alexa, lights off'; she ordered 6 lamps, and the delivery photo shows my house now owns a sunrise."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
