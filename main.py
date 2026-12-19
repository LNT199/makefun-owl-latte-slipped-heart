"""A sleepy, ruffled owl barista in an apron pours steamed milk into a big mug.

The latte heart comes out lopsided, its point dragged sideways, while the
owl stares at it with total, drowsy concentration.
"""

from pathlib import Path


MAX_BYTES = 1024 * 1024  # 1 MiB


def main() -> None:
    source = Path(__file__).resolve().parent / "owl-latte.jpg"
    data = source.read_bytes()

    if len(data) >= MAX_BYTES:
        raise ValueError(
            f"{source.name} is {len(data)} bytes, which is not under 1 MiB"
        )

    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.png"
        destination.write_bytes(data)
    except OSError:
        output_dir = Path.cwd() / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.png"
        destination.write_bytes(data)

    print(f"Wrote {len(data)} bytes to {destination}")


if __name__ == "__main__":
    main()
