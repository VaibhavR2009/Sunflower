# Sunflower RevF v6 — 100% Amazon Verified Master Shopping List (Uniform 4-Screw / Under-$200 / Zero-Cut Edition)

**Already Owned (Excluded):** Bambu PETG-CF filament, `0.6 mm` hardened steel nozzle (Bambu Lab A1), Arduino Uno, and your already-printed `15_LS_Geared_Rotor_55T`.

> **100% Compatible With Your Already-Printed Pan Rotor (`15_LS_Geared_Rotor_55T`):**
> The Geared Rotor geometry (`128,015.2 mm³`), its `4× M4×35` axial keeper screws, and its `6× M5×16` neck mounting screws are **100% unchanged** from RevF v5 — do **NOT** reprint it!

**Key Upgrades in RevF v6:**
- **15 Screw Sizes → ONLY 4 Screw Sizes** (`M3×12`, `M4×20`, `M4×35`, `M5×16` across just 3 diameters: `M3`, `M4`, `M5`). Eliminated **M6**, **M8 bolts**, and **M10** completely! Only 3 hex Allen keys (`2.5 mm`, `3 mm`, `4 mm`) are needed — **zero wrenches, zero cutting, zero Dremel, zero heat-set inserts**.
- **100% Amazon Prime (Free Shipping on Every Item):** Eliminates MISUMI, ZYLtech, TRC Electronics, Adafruit, and BelMetric — cutting the build from **$244.93 pre-shipping (~$275+ shipped)** down to **$198.93 shipped** (or **$179.80** if you already have common Arduino jumpers, 18 AWG hookup wire, and dry lube on hand).
- **Zero-Compromise Mechanical Upgrades:**
  - Every scissor pivot now rides on **precision-ground hardened `Ø8 mm` steel shafts & 316 SS dowel pins** (tighter and smoother than rolled M8 bolt shanks!).
  - The top platform now rolls on **2 of the extra `608-2RS` ball bearings** from your 10-pack inside integrated low-friction tracks (`11_Top_Roller_Bridge`), eliminating 2× linear shafts, 2× `LM8LUU` bearings, and Tree Supports!
  - Desk C-clamps now bolt to the base with uniform `M5×16` screws and tighten with **vertical-axis 3D-printed `Tr20×4` (45° zero-support) thumbscrews + captive printed nuts** (SF > 20×, zero M10 bolts!).
- **3D-Verified in CadQuery (`build_sunflower_revf.py`):** `95/95` valid BRep solids, `7/7` lift/pan poses with `0` collisions, `0.0001 mm³` rotor diff vs RevF v5, `0.00 mm³` screw/nut clash across all 4 uniform sizes, `0.00 mm³` aligned `Tr20×4` thread overlap (`94.6 mm³` half-pitch interlock), and `28/28` Bambu Lab A1 bed fits (`27/28` print with ZERO supports!).

---

## Grand Total Summary (100% Amazon Prime — Free US Shipping)

| Build Configuration | Amazon Total (Pre-Tax) | Notes |
| --- | ---: | --- |
| **Recommended — Full All-Amazon Cart w/ Mean Well `LRS-75-24` (24 V 3.2 A / 76.8 W)** *(clip 6% coupon on `B0D6347484`; supply spare 3-prong AC cord)* | **$198.93** *(**$199.53** w/o coupon)* | **Under $200 — 100% parts included!** |
| **Zero-Exposed-AC Sealed Brick — `24 V 3 A / 72 W` Brick (`B0FQK3ZZLW` $11.99) + Barrel-to-Screw Adapter (`B0CR8TZ41W` $3.97)** | **$199.10** | **Under $200 — zero AC wiring, includes inline switch & AC cord!** |
| **cULus-Listed Sealed Brick Option — Facmogu `24 V 3 A` (`B07TB3L72F` $14.89) + Adapter (`B0CR8TZ41W` $3.97)** | **$202.00** | Zero exposed AC wiring + cULus certified |
| **If You Already Own Lab Supplies** *(skip Dupont jumpers `-$6.28`, 18 AWG wire `-$6.64`, dry lube `-$6.21`)* | **$179.80** | **Right at $180!** |

> **Stock & Deal Alerts (Live-Checked on Amazon):**
> - `B0CQMHZKBN` (`50× M5×16`, **$3.99**) is a **Limited-Time Deal** (only 4 left; regular backup: `B0GCT1NX4P` 50-pk 304 SS at **$7.99**, 4.7★/218).
> - `B0F5HFTHTQ` (`10× Ø8×70 mm` pins, **$9.99**) had 5 left (backup: `B0DQY95Z79` 10-pk at **$14.29**).
> - `B0G59NXMK7` (`2× LM8LUU`, **$7.59**) had 6 left (well-rated 4-pk backup w/ 2 spares: `B0D5BHGZJ4` at **$9.79**, 4.4★/33).
> - `B0CQ2S44S4` (`10× 8 mm` collars, **$7.29**) has Dec 30–Jan 2 shipping (fast Prime 12-pk backup: `B0F675R8YF` at **$8.79**, 4.6★/11).

---

## 1. Motors, Drivers, Power Supply, Leadscrew & Coupler — Amazon ($85.23 Subtotal)

| # | Item & Verified Specs | Qty Needed (Pack) | Rating | Live Price | Verified Amazon Link |
| --- | --- | --- | --- | ---: | --- |
| 1 | **NEMA 23 Lift Stepper** — STEPPERONLINE `23HS22-2804S` (`57×57×56 mm`, `1.24 N·m`, `2.8 A`, `Ø6.35×21 mm` shaft) | 1 (1-pk) | 4.7★ (204) | $25.99 | [Amazon B00PNEPF5I](https://www.amazon.com/dp/B00PNEPF5I) |
| 2 | **NEMA 17 Pan Stepper (38 mm)** — STEPPERONLINE `17HE15-1504S` (`42×42×38 mm`, `0.42 N·m`, `1.5 A`, `Ø5×23.5 mm` D-shaft + `1 m` cable) | 1 (1-pk) | 4.6★ (734) | $10.99 | [Amazon B0B38GX54H](https://www.amazon.com/dp/B0B38GX54H) |
| 3 | **TB6600 Stepper Motor Drivers** — Ophiner 2-Pack (`9–42 V` DC, `0.5–4.0 A`, `5 V` Arduino STEP/DIR) | 2 (2-pk) | 4.4★ (17) | $16.19 | [Amazon B0H2HF1GKX](https://www.amazon.com/dp/B0H2HF1GKX) |
| 4 | **24 V Power Supply (Option A)** — Mean Well `LRS-75-24` (`24 V 3.2 A / 76.8 W`, UL62368-1; wire spare 3-prong AC cord)<br>*(Option B, zero AC wiring: [24V 3A Brick B0FQK3ZZLW](https://www.amazon.com/dp/B0FQK3ZZLW) `$11.99` or [cULus B07TB3L72F](https://www.amazon.com/dp/B07TB3L72F) `$14.89` + [Barrel-to-Screw B0CR8TZ41W](https://www.amazon.com/dp/B0CR8TZ41W) `$3.97`)* | 1 (1-pk) | 4.5★ (57) | $15.79 | [Amazon B019GYOHGI](https://www.amazon.com/dp/B019GYOHGI) |
| 5 | **Pre-Cut 200 mm `Tr8×2` Single-Start Leadscrew + Flanged Brass Nut** (`2 mm` pitch, **1-start / `2 mm` lead — SELF-LOCKING!**, NO CUT!) | 1 (1-pk) | 4.3★ (185) | $8.49 | [Amazon B07R4S9XLV](https://www.amazon.com/dp/B07R4S9XLV) |
| 6 | **Flexible Beam Shaft Coupler (`6.35 mm → 8 mm`)** — CNC Aluminum `Ø19 × 25 mm` (carries pure torque; `F8-16M` takes 100% thrust!) | 1 (2-pk) | 4.6★ (27) | $7.78 | [Amazon B0FN7849B7](https://www.amazon.com/dp/B0FN7849B7) |
| | **Section 1 Subtotal** | | | **$85.23** | |

---

## 2. Pre-Cut Hardened Linear Shafts, Dowel Pins & Shaft Collars — Amazon ($33.26 Subtotal — ZERO CUTTING!)

| # | Item & Verified Specs | Qty Needed (Pack) | Rating | Live Price | Verified Amazon Link |
| --- | --- | --- | --- | ---: | --- |
| 7 | **Pre-Cut `Ø8 × 150 mm` Hardened Linear Shafts** — Litoexpe (base linear rails; top uses `608-2RS` rollers!) | 2 (2-pk) | 4.5★ (111) | $5.99 | [Amazon B0BNL57QGL](https://www.amazon.com/dp/B0BNL57QGL) |
| 8 | **Pre-Cut `Ø8 × 200 mm` Hardened Chrome Linear Shafts** — uxcell (`C45`, `58–64 HRC`, 4× scissor cross-shafts!) | 4 (4-pk) | 4.8★ (48) | $9.99 | [Amazon B0D2BJ5F38](https://www.amazon.com/dp/B0D2BJ5F38) |
| 9 | **Pre-Cut `Ø8 × 70 mm` 316 SS Dowel Pins** — M METERXITY (`8×` double-shear stub pins + 2 spares!) | 8 (10-pk) | 4.4★ (16) | $9.99 | [Amazon B0F5HFTHTQ](https://www.amazon.com/dp/B0F5HFTHTQ) |
| 10 | **`8 mm` Steel Shaft Lock Collars** — uxcell (`8 mm ID × 14 mm OD × 7 mm width`, `2×` T8 leadscrew + `8×` cross-shafts!) *(fast Prime 12-pk alt: [B0F675R8YF](https://www.amazon.com/dp/B0F675R8YF) $8.79, 4.6★)* | 10 (10-pk) | 4.0★ (4) | $7.29 | [Amazon B0CQ2S44S4](https://www.amazon.com/dp/B0CQ2S44S4) |
| | **Section 2 Subtotal** | | | **$33.26** | |

---

## 3. Bearings & Dry Film Lubricant — Amazon ($34.87 Subtotal)

| # | Item & Verified Specs | Qty Needed (Pack) | Rating | Live Price | Verified Amazon Link |
| --- | --- | --- | --- | ---: | --- |
| 11 | **`LM8LUU` Long Linear Ball Bearings** — uxcell (`8×15×45 mm`, base drive carriage) *(4-pk 4.4★ alt: [B0D5BHGZJ4](https://www.amazon.com/dp/B0D5BHGZJ4) $9.79)* | 2 (2-pk) | uxcell | $7.59 | [Amazon B0G59NXMK7](https://www.amazon.com/dp/B0G59NXMK7) |
| 12 | **`6810-2RS` Lazy Susan Bearings** — uxcell (`50×65×7 mm`, double seal, GCr15 chrome steel) *(budget alt: [B0HKSQVPP4](https://www.amazon.com/dp/B0HKSQVPP4) $8.99)* | 2 (2-pk) | 4.6★ (185) | $9.79 | [Amazon B082PXZLJT](https://www.amazon.com/dp/B082PXZLJT) |
| 13 | **`F8-16M` Axial Thrust Bearings** — uxcell (`8×16×5 mm`, 52100 chrome steel w/ brass cage, `C0 = 3.0 kN`) | 1 (2-pk) | 4.7★ (95) | $6.29 | [Amazon B07PMRH7NJ](https://www.amazon.com/dp/B07PMRH7NJ) |
| 14 | **`608-2RS` Radial Ball Bearings** (`8×22×7 mm`, double seal: `1×` leadscrew radial + `2×` top scissor rollers + 7 spares!) | 3 (10-pk) | 4.3★ (117) | $4.99 | [Amazon B0CX8CDL7D](https://www.amazon.com/dp/B0CX8CDL7D) |
| 15 | **Dry Film Lubricant** — 3-IN-ONE Lock Dry Lube (`2.5 oz`, quick-dry non-dirt-attracting clear film for `Tr8×2` & pivots) | 1 (1-pk) | 4.5★ (4,385) | $6.21 | [Amazon B00R18XU7E](https://www.amazon.com/dp/B00R18XU7E) |
| | **Section 3 Subtotal** | | | **$34.87** | |

---

## 4. Limit Switches & Wiring — Amazon ($18.91 Subtotal)

*(Note: Sunflower is driven via webcam face-tracking over Arduino USB serial (`monitor_arm.py`), and the 10-pack of micro limit switches below leaves **8 spare SPDT momentary switches** if you ever want manual jog buttons!)*

| # | Item & Verified Specs | Qty Needed (Pack) | Rating | Live Price | Verified Amazon Link |
| --- | --- | --- | --- | ---: | --- |
| 16 | **Micro Limit Switches w/ Roller Lever** — HiLetgo KW12-3 (`2×` LOW/HIGH endstops + 8 spares!) | 2 (10-pk) | 4.6★ (747) | $5.99 | [Amazon B07X142VGC](https://www.amazon.com/dp/B07X142VGC) |
| 17 | **Dupont Jumper Wires** — ELEGOO 120 pcs (`40 M-M + 40 M-F + 40 F-F`, 20 cm — Arduino ↔ TB6600 & endstops) | ~16 (120-pk) | 4.8★ (15,420) | $6.28 | [Amazon B01EV70C78](https://www.amazon.com/dp/B01EV70C78) |
| 18 | **18 AWG 2-Conductor Red/Black OFC Power Wire** (`10 ft` pure oxygen-free copper — 24 V PSU → 2× TB6600) | ~3 ft (10 ft) | 4.6★ (78) | $6.64 | [Amazon B0D12T5SX3](https://www.amazon.com/dp/B0D12T5SX3) |
| | **Section 4 Subtotal** | | | **$18.91** | |

---

## 5. Uniform 4-Screw Metric Fasteners (ONLY `M3×12`, `M4×20`, `M4×35`, `M5×16`!) — Amazon ($26.66 w/ Coupon / $27.26 Reg.)

Down from **15 screw sizes across 6 diameters (25 BelMetric SKUs, $58.91)** to **ONLY 4 screw sizes across 3 diameters (4 Amazon packs, $26.66)** — zero M6, zero M8 bolts, zero M10!

| # | Amazon Pack & Exact Verified Piece Counts | Rating | Live Price | Verified Amazon Link |
| --- | --- | --- | ---: | --- |
| 19 | **M2–M5 Grade 10.9 SHCS + Hex Nuts + Flat Washers Kit (860 pcs, Variant `860pcs 2`)** — Verified counts: **`20× M3×12`** (need 19), **`60× M3` nuts** (need 15), **`10× M4×20`** (need 10), **`40× M4` nuts** (need 10), **`40× M4` flat washers** (need 4), **`5× M5×16`**, **`15× M5` nuts**, **`15× M5` flat washers** (need 4)! *(Clip 6% Amazon coupon for **$9.39**!)* | 4.6★ (1,652) | **$9.39** *(reg $9.99)* | [Amazon B0D6347484](https://www.amazon.com/dp/B0D6347484?th=1) |
| 20 | **`M4 × 35 mm` DIN 912 SHCS (30-Pack, 304 SS)** — Covers **`4× M4×35`** for your **already-printed Rotor Axial Keeper** (+ 26 spares)! | 4.7★ (218) | $7.99 | [Amazon B0GCSLRYPJ](https://www.amazon.com/dp/B0GCSLRYPJ) |
| 21 | **`M5 × 16 mm` DIN 912 SHCS (50-Pack, 304 SS)** — Combined w/ kit = **`55× M5×16`** (covers ALL `42×` structural M5 bolts incl. `6×` already-printed Rotor Neck)! *(Backup if deal ends: [B0GCT1NX4P](https://www.amazon.com/dp/B0GCT1NX4P) $7.99)* | 4.5★ (103) | $3.99 | [Amazon B0CQMHZKBN](https://www.amazon.com/dp/B0CQMHZKBN) |
| 22 | **`M5` DIN 934 Hex Nuts (100-Pack, 304 SS)** — Combined w/ kit = **`115× M5` nuts** (need 42 → 73 spares)! | 4.8★ (39) | $5.29 | [Amazon B0F1XY4QPQ](https://www.amazon.com/dp/B0F1XY4QPQ) |
| | **Section 5 Subtotal (with 6% coupon / without coupon)** | | **$26.66 / $27.26** | |

---

## 6. Complete Uniform 4-Screw Assembly Map (75 Screws Total — Only 3 Allen Keys!)

| Screw Size | Allen Key | Qty Needed | Qty Supplied | Exact Locations & Verified Fit |
| --- | --- | ---: | ---: | --- |
| **`M3 × 12 mm`** SHCS | `2.5 mm` | **19×** | **20×** *(+ 60 M3 nuts)* | • `4×` (+ 4 M3 nuts): Flipped `Tr8×2` brass nut → `07_Base_Drive_Carriage` (captive pockets)<br>• `4×` (no nuts): Inverted NEMA 17 → `10_Top_Platform_Chassis` (`8 mm` web + `4 mm` thread)<br>• `1×` (+ 1 M3 nut): `17_Pan_Pinion_15T` → NEMA 17 D-flat<br>• `2×` (+ 2 M3 nuts): Base linear rod anti-spin lock → `03_Left_Rod_Support`<br>• `8×` (+ 8 M3 nuts): `09c_StubPin_Pinch_Collar` locking the 8× `Ø8×70 mm` stub dowel pins |
| **`M4 × 20 mm`** SHCS | `3.0 mm` | **10×** | **10×** *(+ 40 M4 nuts)* | • `6×` (+ 6 M4 nuts): `12_LS_Bottom_Retainer_Ring` → Deck → `13_LS_Stator_Housing` *(unchanged)*<br>• `4×` (no nuts): `19_VESA_75_100_Plate` (`12.5 mm` thick) → Monitor VESA 75/100 (`7.5 mm` thread depth; use included M4 washers if monitor holes are shallow!) |
| **`M4 × 35 mm`** SHCS | `3.0 mm` | **4×** | **30×** *(+ 40 M4 washers)* | • `4×` (+ 4 M4 nuts + 4 M4 washers): `16_LS_Axial_Keeper_Plate` → **Already-Printed `15_LS_Geared_Rotor_55T`** *(100% UNCHANGED!)* |
| **`M5 × 16 mm`** SHCS | `4.0 mm` | **42×** | **55×** *(+ 115 M5 nuts, 15 washers)* | • `6×` (+ 6 M5 nuts): `18_Monitor_Neck_Column` → **Already-Printed `15_LS_Geared_Rotor_55T`** *(100% UNCHANGED!)*<br>• `8×` (+ 8 M5 nuts): `06_Base_Side_Rail_L/R` → `01_Base_Plate`<br>• `4×` (+ 4 M5 nuts): `02_NEMA23_Motor_Mount` → `01_Base_Plate`<br>• `4×` (+ 4 M5 nuts + 4 M5 washers): NEMA 23 motor → `02_NEMA23_Motor_Mount` faceplate<br>• `2×` (+ 2 M5 nuts): `03_Left_Rod_Support` → `01_Base_Plate`<br>• `2×` (+ 2 M5 nuts): `04_Right_Thrust_Bearing_Block` → `01_Base_Plate`<br>• `4×` (+ 4 M5 nuts): `05_Right_Bearing_End_Cap` → `04_Right_Thrust_Bearing_Block`<br>• `4×` (+ 4 M5 nuts): `06b_Fixed_Pivot_Inner_Block` (2×) → `01_Base_Plate`<br>• `4×` (+ 4 M5 nuts): `19_VESA_75_100_Plate` → `18_Monitor_Neck_Column` (5-height slots)<br>• `4×` (+ 4 M5 nuts): `20_Desk_C_Clamp_Bracket` (2×) → `01_Base_Plate` |
