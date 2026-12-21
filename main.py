import os

LINE = (
    "Five more minutes, I beg you: in my dream you had just apologized, "
    "resigned, and started teaching the sunrise to wait its turn."
)


def main():
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "line.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
