import os

ENTRY = """KITCHEN SANTAL: 10.00 g concentrate
Top 1.40 g: bergamot FCF 0.60; cardamom CO2 0.45; violet leaf absolute 10% in ethanol 0.35.
Heart 2.60 g: Hedione 1.20; orris butter 10% in ethanol 0.80; Virginia cedarwood 0.60.
Base 6.00 g: sandalwood oil 2.20; Iso E Super 1.50; Ambroxan 10% in ethanol 0.80; Ebanol 0.70; Cashmeran 0.40; rectified birch tar 1% in ethanol 0.40.
1.40+2.60+6.00=10.00 g. Sandalwood leads; cardamom/violet open green-spicy, iris powders the cream, cedar is papyrus-dry wood, birch tar only smoke under leather.
On a 0.01 g scale blend base, heart, top in amber glass; swirl, cap, rest 48 h. Dilute 1.80 g concentrate + 8.20 g perfumer's ethanol = 10.00 g, 18% EDP. Macerate capped, dark, cool 14 days, swirling daily; rest 48 h, decant off sediment. Wear 2 sprays: creamy wood, not a copy.
Patch-test inside the elbow, wait 24-48 h; do not wear if redness/itching. Check suppliers' IFRA leave-on limits before scaling; keep off broken skin/eyes, from flame/children; never ingest."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
