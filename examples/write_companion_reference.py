"""Write the exact flat input consumed by the sensitivity companion."""

from pathlib import Path

from flat_torus import flat_geodesic_reference, write_companion_reference


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    reference = flat_geodesic_reference(0.25 + 1.25j, 2, 1, start=0.1 + 0.2j)
    json_path, markdown_path = write_companion_reference(root / "results", reference)
    print(json_path)
    print(markdown_path)


if __name__ == "__main__":
    main()
