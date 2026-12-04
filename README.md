# The World in One Day — Friday, 4 December 2026

One image summing up the world's news of Friday, 4 December 2026:
28 stories across 6 regions, with a date-check box and a dated timeline strip.

- Lead: Kyiv declares 4 December a day of mourning after Russian strikes kill
  33 across Ukraine in three days, including 4 at a Kyiv shopping centre;
  Germany summons Russia's envoy over its damaged embassy.
- Also: Kim Jong Un ends his first state visit to China in 15 years; India's
  parliament passes women's reservation bills; Nvidia's Jensen Huang tells
  the US Senate AI chips were smuggled to China; a Houthi missile is
  intercepted over Riyadh; gold jumps as Bitcoin sinks; the UN warns the
  record El Nino will persist into next year.
- 21 more stories from Indonesia to Venezuela, plus chess and football.
  Deaths in the timeline are dated 1-2 Dec, not 4 Dec.

## Build

`draw.py` (Python 3, Pillow, DejaVu/Liberation fonts) draws `entry.png`
(1024×1024, under 1 MiB, byte-identical on every run). `main.ts` (Node 22,
standard library only) copies it to the output directory.

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Facts were researched from AP, Reuters and AFP wires (via SCMP and Qatar
Tribune), the UN and national wires. See PREP.md.
