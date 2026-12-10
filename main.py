"""Sauvage at Home: One DIY Recipe.

Writes one short original inspired-by DIY recipe to /output/entry.txt
(or $ENTRY_OUTPUT_DIR/entry.txt). Stdlib only, deterministic.
"""

import os

RECIPE = """SAUVAGE AT HOME - inspired-by DIY, not the commercial formula. Makes 50 mL eau de parfum, 20%.

CONCENTRATE (10 mL) - mix in a dark glass bottle, base first:
- Ambroxan 10%: 2.0 mL (40 drops)
- Vanilla absolute 10%: 2.0 mL (40 drops)
- Lavender oil: 1.2 mL (24 drops)
- Star anise oil: 0.3 mL (6 drops)
- Sichuan pepper oil: 0.5 mL (10 drops)
- Bergamot oil (Calabrian): 2.0 mL (40 drops)
- Perfumer's alcohol: 2.0 mL; swirl, don't shake hard.

MACERATE 14 days, capped, dark and cool; shake once daily. Bergamot opens fresh; the peppered lavender-anise heart follows; ambroxan and vanilla dry down warm and musky.

DILUTE: pour the 10 mL concentrate into 40 mL perfumer's alcohol (95%) = 50 mL at 20%. Rest 48 hours, filter if cloudy, then bottle.

SAFETY: patch-test 1 drop on your inner arm, wait 24 h. Alcohol is highly flammable - no flames or heat. Ventilate, wear gloves, keep out of eyes. Store sealed, cool, dark, away from children. Bergamot is phototoxic: no sun on applied skin.
"""


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
