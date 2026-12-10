try:
    import os
except ImportError as exc:
    raise SystemExit("The standard-library os module is required.") from exc


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    temporary = os.path.join(output_dir, "entry.txt.tmp")
    with open(temporary, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(
            "Late again: my commute and my meeting had the same start time, "
            "and only one of them can move.\n"
        )
    os.chmod(temporary, 0o644)
    os.replace(temporary, destination)


if __name__ == "__main__":
    main()
