import os

ENTRY = "★☆☆☆☆ Ambience: thick enough to chew. Chicken: cremated. Service: the chef fanned me with a tea towel, whispering, 'Please — not the landlord.'"


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
