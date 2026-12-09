#!/usr/bin/env python3
"""Writes the entry text for 'A Recipe Written by a Homesick Starship Cook'."""
import os

TEXT = """Mother's Sinigang, Aboard the ISV Kalayaan

No tamarind out here — so: one ration pack of dried calamansi, ship water, and the last of the ginger Mother dried on our balcony three monsoons ago. It still smells like rain on her roof.

Simmer with rehydrated pork and whatever green the hydroponics forgives today. Sour it until your eyes sting. Serve in the dented tin cup, the one she packed.

Eat it slow, the way she taught you. Taste home. Then wash the cup, and miss her properly."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
