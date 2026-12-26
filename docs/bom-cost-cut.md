# Lowest cost pass over the whole parts list (started 26 Dec 2026)

Owner: "overhaul the BOM to get the price over everything down as low as humanly possible". Rules: the bom.csv changes only after the owner's yes; prices only from a live page; no eBay (D-85); worse accuracy, safety or life is listed apart. D-541 to D-549 are free.

**Start:** £7,229.68. With the air set (D-540): **£7,262.97**. No saving is approved yet.

## Price checks sent to Antigravity, 26 Dec 2026, 00:54
They run one after another. Answers land in `C:/Users/FQN/claude-antigravity/outbox/<task id>.json` (field `reply`). To wait for one: `node C:/Users/FQN/claude-antigravity/ask.mjs --wait <task id>`. **Do not send them again.** Order they run in = order of this table.

| Prompt | Task id | Lines | £ now |
|---|---|---|---|
| 01 motors | 20261226005443-d1840f | M10 M09 M14 E05 E04 E45 E36 | 560.66 |
| 02 bench | 20261226005446-0f132b | T02 T03 T04 T05 T06 T07 T09 T10 T11 T12 T13 T18 T19 F10 F18 F22 | 389.23 |
| 04 measuring, PC, tools | 20261226005449-940785 | E39 E40 X01 X02 X05 X10 X06 X30 X22 X23 X28 S06 S07 S13 X24 | 660.59 |
| 03 AliExpress electric | 20261226005456-d9b0a7 | E07 E08 E10 E13 E17 E18 E21 E15 N03 E09 A05 | 224.64 |
| 05 UK cabinet | 20261226005459-a84e91 | E23 E06 E31 E32 E34 E37 E44 E28 E25 E12 E24 E01 | 493.00 |
| 06 cables | 20261226005502-231fd9 | S04 E43 E35 E41 E42 E46 E38 E14 | 228.71 |
| 07 spindle, air, box | 20261226005510-6a14f0 | S01 S02 S05 S10 P07 N01 N02 | 2,119.56 |
| 08 rails, screws | 20261226005513-cbd0ac | M05 M01 M02 M03 M13 M08 M15 M16 A12 | 791.97 |
| 09 metal plates | 20261226005516-d70a2c | M11 G16 G17 M12 M17 M18 M19 | 1,047.33 |
| 10 casting | 20261226005519-34a4e6 | F01 F03 F04 F06 F12 F17 F24 F35 F36 S03 X25 X26 X27 | 426.88 |

Not sent, for Claude by curl (Westfield): `X18`, `X20`, `X21` (£97.54). `P01` to `P06` were checked for D-540.

Prompts and two price readers (`amz.py` for Amazon items and searches, `page.sh` for other shops): `C:/Users/FQN/AppData/Local/Claude-Data/claude_pzs8sxrjxfjjc/side-session-notes/local_b454aca6-ed53-4863-9a1b-44fceb948a99/bom-cut/`. Screwfix, omc-stepperonline.com and Mesa gave no price to curl.

## Bridge limit, waits for the owner
`C:/Users/FQN/.gemini/config/sidecars/claude-bridge/bridge.mjs` starts a task only when none is running (line 133) and at most 10 an hour (line 16). The two tasks of 25 Dec were queued, not run together. Ten at once needs a change to line 133 and the owner turning "Claude bridge" off and on. Not known: whether Antigravity itself runs ten chats. Risks: its README says some users report suspended accounts, and there is one shared browser profile.

## First finds by Claude (Amazon UK, live curl 26 Dec 2026, free delivery shown; the full figures on each page are NOT checked yet)
| Line | Now | Candidate | £ | Saves | Worse / to check |
|---|---|---|---|---|---|
| F24 thermostat | 28.89 listed, 33.99 today | [plug-in thermostat](https://www.amazon.co.uk/dp/B0CMD9LQ8G) | 10.99 | 17.90 | range to 50 C and 10 A not checked |
| E40 disk | 37.95 | [Ediloca 128 GB NVMe](https://www.amazon.co.uk/dp/B0GLGJZMPW) | 21.67 | 16.28 | half the size |
| E39 memory | 49.95 | [Crucial 4 GB 2400](https://www.amazon.co.uk/dp/B019FRDKWI) | 31.55 | 18.40 | half the memory: check LinuxCNC's need |
| T12 glue | 11.99 | [DUO D3 1 L](https://www.amazon.co.uk/dp/B0CDWP4PDH) | 7.97 | 4.02 | D3, the line allows D3 or D4 |
| E34 | 22.98 | leave out the red push button | 14.99 | 7.99 | it is in no circuit (118th session); owner's yes needed |
| E12 backplate | 83.20 | a cut piece instead of a 1000 x 1000 sheet | - | - | Amazon has 300 x 600 x 2 at 22.56 (B0DHHCS778): too small for 820 x 330 |
| M12 + M19 | 108.10 + 87.32 delivery | one JLCCNC basket for M12, M17, M18 and the rack of A12 | - | - | only the owner's basket shows it |

**Prices that rose since they were listed (bom.csv not changed):** F24 +5.10, E13's 1.5 mm2 wire +2.02 (12.82, was 10.80), F06 +1.50 (34.25), T09 +0.60 (7.59), E24 +0.48 (16.79). S02 fell by 0.21 (171.08). `F03` shows no price: probably out of stock.
**Two faults to look at:** the wire in `E13` (B0CKLL45P3) is titled green-yellow earth cable, but the line uses it as mains wire. The barrel nuts in `T07` (B09W9YJ3RL) are titled 8 mm x 18 mm, the line says 12 mm diameter.
**Unchanged today:** X05, X10, E39, E40, E23, E34, E37, E41, E42, E44, F12, F17, S03, F36, X30, S05's bucket, S07, X22, X24's vise, T03, T05, T06, T18's pulls.
