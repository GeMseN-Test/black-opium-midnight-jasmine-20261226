import os

TEXT = (
    "Midnight Jasmine: bitter coffee against warm vanilla. "
    "For 20 g: perfumer's alcohol 15.4 g, vanilla absolute 1.2 g, "
    "coffee absolute 0.7 g, jasmine sambac 0.6 g, orange blossom 0.4 g, "
    "pear accord 0.5 g, pink pepper 0.2 g, patchouli 0.5 g, cedarwood 0.5 g. "
    "Stir vanilla and coffee into alcohol first, then jasmine, orange blossom "
    "and pear; add pink pepper, patchouli and cedar last. Seal in dark glass, "
    "shake daily, macerate 14 days, rest chilled 48 hours, filter. "
    "Patch-test one drop on inner elbow; wait 24 hours. Stop if red or itchy; "
    "avoid eyes, broken skin and sunlight on sprayed skin."
)


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
