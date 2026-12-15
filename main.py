import os

TEXT = (
    "Kitchen Belle, an inspired-by blend (15g concentrate + 85g alcohol = 100g). "
    "Top: blackcurrant 1.5g, pear 2g. Heart: iris 2g, jasmine 2.5g, orange "
    "blossom 2g. Base: praline 2g, vanilla 1.5g, patchouli 0.5g, tonka bean 1g "
    "(notes total 15g). "
    "1) Weigh each fragrance oil into a clean glass vial on a 0.1g kitchen "
    "scale, base first, then heart, then top. 2) Add 85g perfumer's alcohol, "
    "cap tightly, shake 30 seconds. 3) Macerate 14 days in a dark cupboard, "
    "shaking once a day; rest 48 hours in the fridge and filter if cloudy. "
    "4) Bottle, label with the date, and wait one more week before wearing. "
    "Patch test first: dab one drop on your inner elbow, wait 24 hours, and "
    "stop use if redness or itching appears."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
