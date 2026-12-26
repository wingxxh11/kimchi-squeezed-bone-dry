import os

ENTRY = "Butter 2 thick shokupan slices, layer 50g mozzarella, 50g sharp cheddar and 40g kimchi squeezed bone-dry, cook low 3 min a side till deep gold, so tang and heat cut richness without sogging the crumb."


def validate(entry):
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 200, "entry length must be between 1 and 200 characters"
    assert any(ch.isdigit() for ch in entry), "entry must contain a digit"
    assert "kimchi" in entry, "entry must contain kimchi"
    assert "shokupan" in entry, "entry must contain shokupan"
    assert entry.endswith("."), "entry must end with a period"
    assert "butter" in entry.lower(), "entry must contain butter"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
