import os

os.umask(0o022)

LINE = (
    "When the Wi-Fi dies, I'll turn dinner into a podcast with a captive "
    "family audience, no skip button for the sponsor reads about salt, "
    "and dessert withheld until the cliffhanger resolves."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
