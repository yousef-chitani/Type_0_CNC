# `Type_0_v6` Cost-Reduction Options (8 Dec 2026)

> **Status:** **Section 1 swaps + 8 exact-spec Amazon UK swaps + `F01` (4.66 + 1.26 kg Ampreg 30), `F03` (IWE 1–3 mm), `E06` (£0.00), `T09` (carbon steel 20-pack) applied to `docs/bom.csv` on 8 Dec 2026** (alongside full logged-in AliExpress audit & replacements). Only `G16`/`E12` (Express Metals Swansea) and `M12` (JLCCNC as-machined) remain pending.
> **Updated Baseline (8 Dec 2026, 105/105 priced):** Phase 1 **£5,016.49** · Phase 2 **£820.96** · Full BOM **£5,837.45** (was £6,177.33; **−£339.88** net) · Target **£5,500** (−£337.45 needed).

All prices below were verified live on **8 Dec 2026** (inc VAT, delivered or collected in Swansea `SA2`/`SA6`).

---

## 1. Live-Verified Swaps Ready to Apply (~£346–£372 saved)

| BOM | Current (`bom.csv`) | Verified Alternate (8 Dec 2026) | New Cost | Saving | Links & Notes |
|---|---|---|---:|---:|---|
| **`N02`** | £253.16 | **MDP Supplies Swansea (`SA6 8RU`)**: `Alu Econ 2440×1220×3 mm` white ACM (`ALE0050`, 0.15 mm skin, 3 in stock, **free Swansea collection £40.74**) cut on owner table saw + **PlasticSheets.com**: 4× pre-cut 5 mm Foam PVC (£23.54) + 2× `776×323` **4 mm** clear solid PC doors (£49.58) + £20.34 Economy-Large delivery *(or £148.73 with full `1220×610` 5 mm PVC sheet £38.07)* | **£134.20** *(£148.73)* | **£118.96** *(£104.43)* | [MDP ACM](https://www.mdpsupplies.co.uk/substrates-signs/alucomposite), [MDP Swansea](https://www.mdpsupplies.co.uk/contact-us), [PlasticSheets PC](https://www.plasticsheets.com/clear-polycarbonate/), [PlasticSheets PVC](https://www.plasticsheets.com/foam-pvc-white-5mm/). Leaves ~1 m² spare 3 mm ACM. |
| **`E06`** | £98.99 | Replace Schneider Preventa `XPSAC5121` with hardwired latching 24 V E-stop circuit using existing **`E07`** Schneider `LC1D09BDC` NO auxiliary contact + `E08` (2 NC) + `E21` (NO reset) = **£0.00**, or add 1× extra Phoenix Contact `2966171` 24 V DIN relay for isolated Mesa `7i76EU` status (**£11.12**) | **£11.12** *(£0.00)* | **£87.87** *(£98.99)* | [Amazon UK Phoenix Contact 2966171](https://www.amazon.co.uk/dp/B0180W5GRG) (free delivery £35+). |
| **`E04`** | £136.06 | **StepperOnline DE warehouse** `S-500-48` (500 W 48 V 10.5 A, 7 in stock) = **£44.04**, added to existing DE DHL Paket parcel with `M09`/`M14` *(allow ~£5–£10 for extra 1.1 kg DE shipping delta)* | **£44.04** *(+~£5–£10 ship)* | **~£82–£92** | [StepperOnline](https://www.omc-stepperonline.com/). Replaces RS `SDR-480-48` (£136.06). *(Note: panel-mount enclosed PSU, not DIN-rail — check mounting on `E12` backplate.)* |
| **`F03`** | £103.44 | **Amazon UK (free UK delivery):** 2 × 25 kg `Aquacadabra German Quartz 1/8" (~3 mm)` **£54.98** *(or `3/16"` ~4.8 mm £55.98; or `IWE 1–3 mm Filter Gravel` 2 × 25 kg **£50.00**)* | **£54.98** *(£50.00)* | **£48.46** *(£53.44)* | [Aquacadabra 1/8"](https://www.amazon.co.uk/dp/B07P8RQ75B), [Aquacadabra 3/16"](https://www.amazon.co.uk/dp/B07P8RXQH2), [IWE 1–3 mm](https://www.amazon.co.uk/dp/B0B7B9V8XB). Replaces GCL (£29.04 + £74.40 pallet delivery). *(Resins 'R' Us checked and rejected: £121.50 delivered to `SA2`.)* |
| **`F12`** | £21.98 | **Amazon UK (free delivery bundled w/ `F03`):** `Simoniz Original Carnauba Car Wax 150 g` (£9.55) + `G4GADGET Clear Polypropylene Packing Tape 48 mm×66 m 3-pack` (£3.99) | **£13.54** | **£8.44** | [Simoniz Carnauba](https://www.amazon.co.uk/dp/B003SEXTYY), [G4GADGET PP Tape](https://www.amazon.co.uk/dp/B0DGRG473J). Replaces Easy Composites (£14.90 + £7.08 FedEx). |

### Checked & Rejected
- **`M09`/`M10`/`M14`/`E05` (StepperOnline all-CN single shipment):** Live cart to `SA2 0AA` (10.92 kg) came to **£473.88 DDP** (£269.61 subtotal + £110.41 FedEx Express IEN + £93.86 prepaid tax) — **£71.45 more expensive** than the current split DE+CN cart (**£402.43**). **Keep split DE+CN.**

---

## 2. Additional Pending Levers to Reach £5,500

| BOM | Current (`bom.csv`) | Lever | Est. Saving | Notes |
|---|---|---|---:|---|
| **`G16` + `E12`** | £534.59 | **Express Metals Swansea** (`sales@expressmetals.co.uk`, `01792 797930`, Winch Wen `SA1 7ER`) local collection quote for `6 mm` base plate, flat bars, `2 mm` backplate (and tubes if cheaper than K I Metals £189.64 w/ `1×500 mm` trick) | **~£150–£220** | Online ceiling currently carries £304 at metals4U for two full `1000×1000` sheets. |
| **`F01`** | £219.13 | Drop Ampreg 30 from `2 × 4.66 kg` (9.32 kg, ~3.9 kg spare) to `1 × 4.66 kg` (tight for 18.6–19.66 L V6 base + small test bricks) or `1 × 4.66 + 1 × 1.17 kg` | **£70–£104** | Check final EG pour volume & test-brick plan before cutting. |
| **`M12`** | £205.64 | Remove JLCCNC bead blasting (as-machined 6061-T6) + self-mill `XRoller_Shim` (£12.43) | **~£25–£40** | **Not evidenced (owner, 11 Dec 2026):** the saving is not taken from a JLCCNC quote and the flatness claim has no source. Do not use without a JLCCNC quote with and without bead blasting. |

---

## 3. Projected Totals

| Scenario | Full BOM (Phase 1 + 2) | Delta vs Current (£6,177.33) |
|---|---:|---:|
| Current `docs/bom.csv` (8 Dec 2026) | **£6,177.33** | — |
| After Section 1 live-verified swaps (`N02`, `E06`, `E04`, `F03`, `F12`) | **~£5,805–£5,831** | −£346 to −£372 |
| + Express Metals Swansea steel (`G16`/`E12`) + `F01` 1× Ampreg 30 | **~£5,480–£5,580** | **−£597 to −£697** |
