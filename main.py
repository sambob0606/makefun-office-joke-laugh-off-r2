import os

JOKE = (
    "Our office fridge says label your food or it gets thrown out, "
    "so my lunch now has a deadline, a stakeholder, and a weekly check-in."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
