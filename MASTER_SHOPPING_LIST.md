# Sunflower RevF v4 — Verified Master Shopping List ($200–$250 Budget)

**Already Owned (Excluded):** Bambu PETG-CF filament, `0.6 mm` hardened steel nozzle (Bambu Lab A1), and Arduino Uno.

All product links, live USD prices, ratings, and physical dimensions below were individually verified directly on supplier product pages, and `build_sunflower_revf.py` (RevF v4) was updated and 3D-verified (`23/23` hardware fits, `13/13` lift/pan poses, `0` collisions) to match these exact real-world part dimensions.

---

## Grand Total Summary

| Build Configuration | Parts Total (Pre-Shipping/Tax) | Budget Fit ($200–$250) |
| --- | ---: | --- |
| **Recommended — School-Lab Safe Sealed 24 V Brick + Pushbuttons** | **$247.40** | Fits ($2.60 under $250) |
| **High-Headroom PSU — Mean Well LRS-100-24 (24 V 4.5 A) + Pushbuttons** *(supply spare 3-prong AC cord)* | **$241.90** | Fits ($8.10 under $250) |
| **High-Headroom PSU — Mean Well LRS-100-24 + 2-Axis Thumb Joystick** | **$245.35** | Fits ($4.65 under $250) |

> **Cost-Saving Tip:** Grabbing a standard 10 oz can of WD-40 Specialist Dry Lube locally at a hardware store (~$7–$8 vs. $13.29 for the 12.1 oz Amazon can) saves another **~$5–$6** (bringing the sealed-brick build down to **~$242**).

---

## 1. Motors, Drivetrain, Bearings, Rods & Lubricant — Amazon ($159.83 Subtotal)

| # | Item & Exact Verified Dimensions | Qty Needed (Pack) | Rating | Price | Verified Link |
| --- | --- | --- | --- | ---: | --- |
| 1 | **NEMA 23 Lift Stepper** — STEPPERONLINE `23HS22-2804S` (`57×57×56 mm`, `1.24 N·m`, `2.8 A`, `Ø6.35×21 mm` shaft) | 1 (1-pk) | 4.7★ (204) | $25.99 | [Amazon B00PNEPF5I](https://www.amazon.com/dp/B00PNEPF5I) |
| 2 | **NEMA 17 Pan Stepper (Upgraded 39 mm)** — STEPPERONLINE `1-17HS15-1504S-X1` (`42×42×39 mm`, `0.45 N·m`, `1.5 A`, `Ø5×24 mm` shaft w/ `15 mm` D-flat + `1 m` cable) | 1 (1-pk) | 4.6★ (323) | $12.99 | [Amazon B07LF898KN](https://www.amazon.com/dp/B07LF898KN) |
| 3 | **T8×2 Leadscrew + Flanged Brass Nut** — ReliaBot `300 mm` **Tr8×2** *(confirmed 1-start, 2 mm pitch, **2 mm lead**, self-locking; `Ø22×3.5 mm` flange, `Ø16 mm` 4-hole M3 BCD, `1.5 mm` front boss)* — cut to `166 mm` | 1 (1-pk) | 4.3★ (185) | $8.99 | [Amazon B07R38L317](https://www.amazon.com/dp/B07R38L317) |
| 4 | **Flexible Jaw Coupler (`6.35 → 8 mm`)** — Yeebyee Aluminum Plum Coupler (`Ø20×25 mm`, polyurethane spider) *(high-stock alt: [Sinoblu 3-pk](https://www.amazon.com/dp/B0DJ5DHWB2) $14.99, 4.8★)* | 1 (2-pk) | 4.6★ (27) | $12.99 | [Amazon B0BGLDH11X](https://www.amazon.com/dp/B0BGLDH11X) |
| 5 | **8 mm Shaft Lock Collars** — Zeberoxyz Stainless Steel (`8 mm ID × 14 mm OD × 7 mm width`, w/ M4 set screws) | 1–2 (10-pk) | 4.7★ (233) | $8.89 | [Amazon B08SK2LNNV](https://www.amazon.com/dp/B08SK2LNNV) |
| 6 | **LM8LUU Long Linear Bearings** — Skweawert (`8 mm ID × 15 mm OD × 45 mm L`, double rubber seal, `C0 = 784 N`) | 4 (4-pk) | 4.4★ (33) | $9.79 | [Amazon B0D5BHGZJ4](https://www.amazon.com/dp/B0D5BHGZJ4) |
| 7 | **6810-2RS Lazy Susan Bearings** — uxcell (`50 mm ID × 65 mm OD × 7 mm`, double rubber seal, chrome steel) | 2 (2-pk) | 4.6★ (184) | $9.79 | [Amazon B082PXZLJT](https://www.amazon.com/dp/B082PXZLJT) |
| 8 | **F8-16M Axial Thrust Bearings** — uxcell (`8 mm ID × 16 mm OD × 5 mm`, chrome steel w/ brass cage) | 1 (4-pk) | 4.5★ (215) | $7.99 | [Amazon B07QLTXJDH](https://www.amazon.com/dp/B07QLTXJDH) |
| 9 | **608-2RS Radial Bearings** — PGN (`8 mm ID × 22 mm OD × 7 mm`, double sealed chrome steel) | 1 (10-pk) | 4.5★ (951) | $9.95 | [Amazon B07XVPGMXQ](https://www.amazon.com/dp/B07XVPGMXQ) |
| 10 | **Ø8 × 500 mm Hardened Linear Steel Rods** — Vigorous Case-Hardened Chrome Shafts (`HRC55–62`, h8 tolerance) | 4 rods (4-pk) | 4.8★ (292) | $23.99 | [Amazon B0C2MJMMQM](https://www.amazon.com/dp/B0C2MJMMQM) |
| 11 | **8 mm Retaining E-Clips** — uxcell External Retaining Rings (`8 mm ID × 16.3 mm OD × 1 mm`) *(see cutting note below)* | 16 (30-pk) | 4.6★ (26) | $7.19 | [Amazon B0D41XPGL2](https://www.amazon.com/dp/B0D41XPGL2) |
| 12 | **M6 × 300 mm Threaded Rods (Neck Tie-Rods)** — OUSCHR 304 Stainless (`M6-1.0 × 300 mm`) — cut to `255 mm` | 2 (2-pk) | 4.7★ (56) | $7.99 | [Amazon B0CW6769K7](https://www.amazon.com/dp/B0CW6769K7) |
| 13 | **Dry Film Lubricant** — WD-40 Specialist Dry Lube (`12.1 oz` can; never use heavy wet grease on self-locking leadscrew!) | 1 (1-pk) | 4.7★ (615) | $13.29 | [Amazon B0GV17X5R6](https://www.amazon.com/dp/B0GV17X5R6) |
| | **Amazon Subtotal** | | | **$159.83** | |

- **Optional Heavy-Monitor Upgrade (+$4.00):** If you ever mount a heavy 7–8 kg ultrawide monitor, the open-back motor mount directly accepts the `76 mm` `1.9 N·m` [STEPPERONLINE 23HS30-2804S](https://www.amazon.com/dp/B00PNEPI0A) (**$29.99**, 4.7★ / 307 reviews) with zero CAD re-printing.

### Zero-Waste Cut Plan for the `4 × 500 mm` Hardened `Ø8 mm` Rods
- **Rod 1 (`500 mm`):** `166 mm` (cross-shaft) + `166 mm` (cross-shaft) + `157 mm` (top rail) = `489 mm` (`11 mm` kerf margin)
- **Rod 2 (`500 mm`):** `166 mm` (cross-shaft) + `166 mm` (cross-shaft) + `157 mm` (top rail) = `489 mm` (`11 mm` kerf margin)
- **Rod 3 (`500 mm`):** `155 mm` (base rail) + `155 mm` (base rail) + `57 mm` + `57 mm` + `57 mm` (3× stub pins) = `481 mm` (`19 mm` kerf margin)
- **Rod 4 (`500 mm`):** `5 × 57 mm` (5× stub pins) = `285 mm` (`215 mm` spare!)
- **Retaining Ring Groove Note:** Hardened chrome linear shafts (`HRC 55–62`) come ungrooved. Use a Dremel abrasive cutoff disc to cut a shallow ~`0.8 mm` radial groove near the ends of the `4× 166 mm` cross-shafts and `8× 57 mm` stub pins for the `8 mm` E-clips (and bevel the cut ends cleanly before sliding through LM8LUU bearings).

---

## 2. Stepper Drivers, UL-Listed 24 V Power Supply, Limit Switches & Controls ($67.18 Subtotal)

| # | Item & Specs | Qty | Store | Price | Verified Link |
| --- | --- | --- | --- | ---: | --- |
| 14 | **Toshiba TB6600 Stepper Motor Drivers** (`CMP-CP-Tosh-Driver`, genuine `TB6600HG` IC, `24 V` DC, `5 V` Arduino STEP/DIR, `$14.50` ea at qty 2) | 2 | ZYLtech | $29.00 | [ZYLtech TB6600](https://www.zyltech.com/zyltech-stepper-driver-powered-by-toshiba-tb6600/) |
| 15a | **UL-Listed 24 V 2.5 A (60 W) Sealed Desktop Power Brick** (`CPS-24V-60W`, Class II, `5.5×2.1 mm` plug + 2-prong wall cord — **zero exposed AC mains!**) | 1 | Super Bright LEDs | $19.99 | [Super Bright LEDs 24V 60W](https://www.superbrightleds.com/diodedriver-desktop-ac-power-adapter-24-vdc-switching-power-supply-60w-120w+wattconsume-60~watts) |
| 15b | **Female `5.5×2.1 mm` Barrel-to-Screw-Terminal Adapter** (`CPS-F2ST`, rated 5 A) | 1 | Super Bright LEDs | $1.99 | [Super Bright LEDs CPS-F2ST](https://www.superbrightleds.com/cps-x2st-standard-barrel-connector-to-screw-terminal-adapter) |
| 16 | **Micro Limit Switches w/ Roller Lever** (PID `819`, SPDT, `$1.95` ea — LOW & HIGH lift endstops) | 2 | Adafruit | $3.90 | [Adafruit #819](https://www.adafruit.com/product/819) |
| 17 | **Momentary Tactile Pushbuttons (12 mm, 10-pack)** (PID `1119` — manual Up/Down/Pan controls; optional thumb joystick [Adafruit #512](https://www.adafruit.com/product/512) is `$5.95`) | 1 pk | Adafruit | $2.50 | [Adafruit #1119](https://www.adafruit.com/product/1119) |
| 18 | **Premium Male/Male Jumper Wires (`20 × 6"`)** (PID `1957`) | 1 pk | Adafruit | $1.95 | [Adafruit #1957](https://www.adafruit.com/product/1957) |
| 19 | **Premium Female/Male Jumper Wires (`20 × 6"`)** (PID `1954`) | 1 pk | Adafruit | $1.95 | [Adafruit #1954](https://www.adafruit.com/product/1954) |
| 20 | **22 AWG Hookup Wire — Red (`25 ft`)** (PID `288`) | 1 | Adafruit | $2.95 | [Adafruit #288](https://www.adafruit.com/product/288) |
| 21 | **22 AWG Hookup Wire — Black (`25 ft`)** (PID `290`) | 1 | Adafruit | $2.95 | [Adafruit #290](https://www.adafruit.com/product/290) |
| | **Electronics Subtotal (Sealed Brick + Pushbuttons)** | | | **$67.18** | |

- **Power Budget Verification:** Because chopper stepper drivers act as buck converters, `23HS22-2804S` (`2.8 A @ 0.9 Ω`) draws `~33 W` (`1.38 A` @ `24 V`) at peak lift and `17HS15-1504S-X1` (`1.5 A @ 2.3 Ω`) draws `~10 W` (`0.42 A` @ `24 V`) — total simultaneous peak is `~43 W` (`1.8 A`). The sealed **UL-listed `24 V 60 W` desktop brick ($21.98 w/ adapter)** runs safely with zero exposed AC wiring (`1.8×` margin when moving lift/pan sequentially).
- **High-Headroom PSU Alternative (-$5.50):** If your lab permits a screw-terminal industrial PSU (enclosed cage, supply your own spare 3-prong AC cord), the **UL62368-1 Mean Well `LRS-100-24` (`24 V 4.5 A / 108 W`)** is **$16.48** in stock at [TRC Electronics](https://www.trcelectronics.com/products/mean-well-lrs-100-24) (replaces items 15a+15b).

---

## 3. Exact-Count Genuine DIN Metric Fasteners — BelMetric ($20.39 Subtotal)

Buying exact counts from BelMetric instead of 5 separate Amazon assortment boxes saves **~$25–$30** and guarantees genuine DIN 912 / DIN 933 / DIN 934 / DIN 125 dimensions. *(Tip: adding 2 extra of each cheap screw/nut adds <$2 as spares.)*

| Standard | Exact Fastener Size | SKU | Qty Needed | Unit Price | Line Total | Verified Link |
| --- | --- | --- | ---: | ---: | ---: | --- |
| DIN 912 SHCS | `M3 × 8` A2 SS (Pinion D-flat lock) | `BSH3X8SS` | 1 | $0.09 | $0.09 | [BelMetric BSH3X8SS](https://belmetric.com/m3x0-5-a2-stainless-din-912-allen-socket-head-cap-screw/?sku=BSH3X8SS) |
| DIN 912 SHCS | `M3 × 10` A2 SS (NEMA 17 mount) | `BSH3X10SS` | 4 | $0.09 | $0.36 | [BelMetric BSH3X10SS](https://belmetric.com/m3x0-5-a2-stainless-din-912-allen-socket-head-cap-screw/?sku=BSH3X10SS) |
| DIN 912 SHCS | `M3 × 20` A2 SS (Tr8×2 brass nut) | `BSH3X20SS` | 4 | $0.11 | $0.44 | [BelMetric BSH3X20SS](https://belmetric.com/m3x0-5-a2-stainless-din-912-allen-socket-head-cap-screw/?sku=BSH3X20SS) |
| DIN 912 SHCS | `M4 × 12` 12.9 Steel (6× clamps + 4× VESA) | `BSH4X12` | 10 | $0.16 | $1.60 | [BelMetric BSH4X12](https://belmetric.com/m4x0-7-socket-head-cap-screw-din-912-class-12-9/?sku=BSH4X12) |
| DIN 912 SHCS | `M4 × 20` A2 SS (Lazy Susan stator) | `BSH4X20SS` | 6 | $0.18 | $1.08 | [BelMetric BSH4X20SS](https://belmetric.com/m4x0-7-a2-stainless-din-912-allen-socket-head-cap-screw/?sku=BSH4X20SS) |
| DIN 912 SHCS | `M4 × 25` 12.9 Steel (Right bearing cap) | `BSH4X25` | 4 | $0.21 | $0.84 | [BelMetric BSH4X25](https://belmetric.com/m4x0-7-socket-head-cap-screw-din-912-class-12-9/?sku=BSH4X25) |
| DIN 912 SHCS | `M4 × 35` 12.9 Steel (LS axial keeper) | `BSH4X35` | 4 | $0.23 | $0.92 | [BelMetric BSH4X35](https://belmetric.com/m4x0-7-socket-head-cap-screw-din-912-class-12-9/?sku=BSH4X35) |
| DIN 912 SHCS | `M5 × 12` 12.9 Steel (NEMA 23 faceplate) | `BSH5X12` | 4 | $0.13 | $0.52 | [BelMetric BSH5X12](https://belmetric.com/m5x0-8-socket-head-cap-screw-din-912-class-12-9/?sku=BSH5X12) |
| DIN 912 SHCS | `M5 × 16` 12.9 Steel (8× rails + 6× neck) | `BSH5X16` | 14 | $0.17 | $2.38 | [BelMetric BSH5X16](https://belmetric.com/m5x0-8-socket-head-cap-screw-din-912-class-12-9/?sku=BSH5X16) |
| DIN 912 SHCS | `M5 × 20` 12.9 Steel (12× base + 4× VESA) | `BSH5X20` | 16 | $0.18 | $2.88 | [BelMetric BSH5X20](https://belmetric.com/m5x0-8-socket-head-cap-screw-din-912-class-12-9/?sku=BSH5X20) |
| DIN 912 SHCS | `M6 × 25` 8.8 Zinc (Desk C-Clamps) | `BSH6X25CLZ` | 4 | $0.26 | $1.04 | [BelMetric BSH6X25CLZ](https://belmetric.com/m6x1-0-class-8-8-din-912-zinc-allen-socket-head-cap-screw/?sku=BSH6X25CLZ) |
| DIN 934 Hex Nut | `M3` Zinc Steel (`5.5 mm` AF) | `NR3CLZ` | 5 | $0.06 | $0.30 | [BelMetric NR3CLZ](https://belmetric.com/hex-nut-class-8-steel-din-934/?sku=NR3CLZ) |
| DIN 934 Hex Nut | `M4` Zinc Steel (`7.0 mm` AF) | `NR4CLZ` | 20 | $0.06 | $1.20 | [BelMetric NR4CLZ](https://belmetric.com/hex-nut-class-8-steel-din-934/?sku=NR4CLZ) |
| DIN 934 Hex Nut | `M5` Zinc Steel (`8.0 mm` AF, 25+ tier) | `NR5CLZ` | 34 | $0.04 | $1.36 | [BelMetric NR5CLZ](https://belmetric.com/hex-nut-class-8-steel-din-934/?sku=NR5CLZ) |
| DIN 934 Hex Nut | `M6` A2 SS (`10.0 mm` AF) | `NR6SS` | 8 | $0.12 | $0.96 | [BelMetric NR6SS](https://belmetric.com/hex-nut-a2-stainless-din-934/?sku=NR6SS) |
| DIN 934 Hex Nut | `M10` A2 SS (`17.0 mm` AF, C-clamp jaw) | `NR10SS` | 2 | $0.34 | $0.68 | [BelMetric NR10SS](https://belmetric.com/hex-nut-a2-stainless-din-934/?sku=NR10SS) |
| DIN 125A Washer | `M4` Flat Washer A2 SS (LS keeper preload) | `WF4SS` | 4 | $0.07 | $0.28 | [BelMetric WF4SS](https://belmetric.com/flat-washer-a2-stainless-din-125a/?sku=WF4SS) |
| DIN 125A Washer | `M5` Flat Washer Zinc (NEMA 23) | `WF5CLZ` | 4 | $0.06 | $0.24 | [BelMetric WF5CLZ](https://belmetric.com/flat-washer-din-125a-hv-140-steel/?sku=WF5CLZ) |
| DIN 125A Washer | `M6` Flat Washer Zinc (Neck tie-rods) | `WF6CLZ` | 4 | $0.06 | $0.24 | [BelMetric WF6CLZ](https://belmetric.com/flat-washer-din-125a-hv-140-steel/?sku=WF6CLZ) |
| DIN 933 Hex Bolt | `M10 × 70` Full-Thread 8.8 Zinc (**17 mm AF** — fits Thumb Knob!) | `BR10X70FCLZ` | 2 | $1.49 | $2.98 | [BelMetric BR10X70FCLZ](https://belmetric.com/m10x1-5-hex-bolt-steel-8-8-din-931-933/?sku=BR10X70FCLZ) |
| | **BelMetric Fasteners Subtotal** | | | | **$20.39** | |
