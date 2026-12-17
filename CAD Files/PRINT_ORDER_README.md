# Sunflower RevF v6 — Recommended 3D Print Order & Fit-Test Guide

**Printer Setup:** Bambu Lab A1 (`256 × 256 × 256 mm`), `0.6 mm` hardened steel nozzle, Bambu PETG-CF (plus a tiny bit of plain PETG or PLA for the `8×` thin `09_Spacer_Washer_1.5mm` rings).

> **Drag & Drop As-Is — Do NOT Rotate Any Part!**
> Every `.step` file inside [`Sunflower_RevF_Print_Parts/`](Sunflower_RevF_Print_Parts/) is already pre-rotated so `Z = 0` sits flat on the build plate. **27 of 28 parts print with ZERO supports** — only `18_Monitor_Neck_Column` uses buildplate-only Tree Supports.

> **Already Printed (`SKIP!`):**
> - [x] `15_LS_Geared_Rotor_55T_x1__PRINT_UPSIDE_DOWN_DISC_ON_BED_NO_SUPPORTS.step` — **100% unchanged from RevF v5.** Do NOT reprint it!

---

## Global Bambu Studio Baseline Settings (`0.6 mm` Nozzle + PETG-CF)

| Setting | Recommended Value | Why |
| --- | --- | --- |
| **Wall Generator** | **Arachne** *(mandatory for gears & threads)* | Keeps narrow `15T`/`55T` gear tips & `Tr20×4` thread crests crisp |
| **Layer Height** | `0.24 mm` structural / **`0.20 mm` gears & clamp threads** | `0.20 mm` gives 20 clean layers per `4.0 mm` pitch on the `Tr20×4` clamp screw |
| **Nozzle / Bed Temp** | `255–265°C` / `75–80°C` Textured PEI + thin glue stick | Strong Z-layer bonding & prevents PETG-CF fusing to PEI |
| **Cooling Fan** | `0%` first 3 layers, `10–30%` normal (`50%` overhangs/bridges) | Maximizes interlayer strength in PETG-CF |
| **Walls / Infill** | `4` walls (`5` on C-clamps & clamp screws), `35–45%` Gyroid | High stiffness & impact resistance |
| **Spool / Drying** | External spool holder *(no AMS Lite)*, dried `65°C` for 6–8 hrs | Prevents PETG-CF stringing & brittle layers |
| **Large Plates (`01`, `10`)** | **Disable Flow Dynamics Calibration line** on front edge | `01_Base_Plate` is `246 × 242 mm` — needs clean front margin |

---

## Why This Print Order?

Always print **small tolerance-critical parts first** (bearings, threads, gears, dowel bores) so you can test-fit your actual Amazon hardware and tune Bambu Studio's **X-Y Hole Compensation** (`±0.05–0.10 mm`) *before* committing filament to the big 5–8 hour prints (`01_Base_Plate`, `10_Top_Platform_Chassis`, `18_Monitor_Neck_Column`).

---

## Stage 1 — Tolerance Calibration & Lazy Susan Fit Check *(Print First!)*

Test your `6810-2RS` bearings, your **already-printed Rotor**, the `Tr20×4` printed clamp threads, and the `Ø8 mm` pinch collar before printing any large plates.

### Plate 1A — Lazy Susan Stack & Pan Pinion (`0.20 mm` layer height, Arachne ON, NO supports)
- [ ] **1×** [`13_LS_Stator_Housing_x1__PRINT_FLAT_NUT_POCKETS_UP_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/13_LS_Stator_Housing_x1__PRINT_FLAT_NUT_POCKETS_UP_NO_SUPPORTS.step) — `4 walls, 40% gyroid`
- [ ] **1×** [`14_LS_Inner_Spacer_Sleeve_x1__PRINT_FLAT_RING_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/14_LS_Inner_Spacer_Sleeve_x1__PRINT_FLAT_RING_NO_SUPPORTS.step) — `4 walls, 100% solid`
- [ ] **1×** [`12_LS_Bottom_Retainer_Ring_x1__PRINT_FLAT_RING_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/12_LS_Bottom_Retainer_Ring_x1__PRINT_FLAT_RING_NO_SUPPORTS.step) — `4 walls, 100% solid`
- [ ] **1×** [`16_LS_Axial_Keeper_Plate_x1__PRINT_FLAT_RING_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/16_LS_Axial_Keeper_Plate_x1__PRINT_FLAT_RING_NO_SUPPORTS.step) — `4 walls, 100% solid`
- [ ] **1×** [`17_Pan_Pinion_15T_x1__PRINT_UPSIDE_DOWN_GEAR_ON_BED_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/17_Pan_Pinion_15T_x1__PRINT_UPSIDE_DOWN_GEAR_ON_BED_NO_SUPPORTS.step) — `100% infill, 40 mm/s outer wall`

> **Stage 1A Fit Check:** Press both `6810-2RS` bearings into `13_LS_Stator_Housing` (should be a firm hand-press fit — never hammer PETG-CF!). Test-stack your **already-printed `15_LS_Geared_Rotor_55T`** + `14_LS_Inner_Spacer_Sleeve` + `16_LS_Axial_Keeper_Plate` with `4× M4×35` + M4 nuts/washers, check smooth zero-wobble spin, check `6× M4` nuts drop into `13_LS_Stator_Housing`, and check `17_Pan_Pinion_15T` slides onto your NEMA 17 D-shaft (`1× M3×12` + M3 nut) and meshes smoothly with the `55T` rotor.

### Plate 1B — Printed Thread & Dowel Pinch-Collar Test (`0.20 mm` layer height, Arachne ON, NO supports)
- [ ] **1× (test)** [`20b_Clamp_Printed_Nut_Tr20x4_x2__PRINT_FLAT_THREADS_VERTICAL_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/20b_Clamp_Printed_Nut_Tr20x4_x2__PRINT_FLAT_THREADS_VERTICAL_NO_SUPPORTS.step) — `4 walls, 100% solid`
- [ ] **1× (test)** [`21_Clamp_Thumb_Screw_Tr20x4_x2__PRINT_UPRIGHT_KNOB_ON_BED_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/21_Clamp_Thumb_Screw_Tr20x4_x2__PRINT_UPRIGHT_KNOB_ON_BED_NO_SUPPORTS.step) — `5 walls, 40% gyroid`
- [ ] **1× (test)** [`09c_StubPin_Pinch_Collar_M3x12_x8__PRINT_FLAT_SIDE_DOWN_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/09c_StubPin_Pinch_Collar_M3x12_x8__PRINT_FLAT_SIDE_DOWN_NO_SUPPORTS.step) — `4 walls, 100% solid`

> **Stage 1B Fit Check:** Thread `21_Clamp_Thumb_Screw` into `20b_Clamp_Printed_Nut` — it should spin smoothly by hand right off the bed. Slip `09c_StubPin_Pinch_Collar` onto an `Ø8×70 mm` dowel pin and tighten `1× M3×12` + M3 nut to verify it locks solidly.

---

## Stage 2 — Base Drive-Train Blocks & Carriage *(Tests Linear Rails, Bearings & Leadscrew)*

### Plate 2A — Leadscrew & Rod Support Blocks (`0.24 mm` layer height, NO supports)
- [ ] **1×** [`03_Left_Rod_Support_x1__PRINT_FLAT_UPRIGHT_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/03_Left_Rod_Support_x1__PRINT_FLAT_UPRIGHT_NO_SUPPORTS.step) — `4 walls, 40% gyroid`
- [ ] **1×** [`04_Right_Thrust_Bearing_Block_x1__PRINT_FLAT_UPRIGHT_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/04_Right_Thrust_Bearing_Block_x1__PRINT_FLAT_UPRIGHT_NO_SUPPORTS.step) — `4 walls, 45% gyroid, 260°C / 15% fan for strong thrust wall`
- [ ] **1×** [`05_Right_Bearing_End_Cap_x1__PRINT_FLAT_FACE_DOWN_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/05_Right_Bearing_End_Cap_x1__PRINT_FLAT_FACE_DOWN_NO_SUPPORTS.step) — `4 walls, 100% solid`
- [ ] **1×** [`02_NEMA23_Motor_Mount_x1__PRINT_UPSIDE_DOWN_BRIDGE_ON_BED_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/02_NEMA23_Motor_Mount_x1__PRINT_UPSIDE_DOWN_BRIDGE_ON_BED_NO_SUPPORTS.step) — `4 walls, 40% gyroid`

### Plate 2B — Base Drive Carriage (`0.24 mm` layer height, NO supports)
- [ ] **1×** [`07_Base_Drive_Carriage_x1__PRINT_FLAT_UPRIGHT_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/07_Base_Drive_Carriage_x1__PRINT_FLAT_UPRIGHT_NO_SUPPORTS.step) — `4 walls, 45% gyroid`

> **Stage 2 Fit Check:**
> - Test-fit `F8-16M` thrust bearing, `608-2RS` bearing, and `4× M5×16` End Cap bolts on `04` + `05`.
> - Press both `LM8LUU` bearings into `07_Base_Drive_Carriage` and bolt your `Tr8×2` brass nut **with the 10 mm barrel pointing left (`-X`)** using `4× M3×12` into the rear captive M3 pockets.
> - Test-slide the carriage on the `2× Ø8×150 mm` rods between `03` and `04`, and test-bolt NEMA 23 to `02` with `4× M5×16` + M5 washers/nuts.

---

## Stage 3 — Base Plate & Base Side Rails *(Complete Working Linear Base!)*

### Plate 3A — Base Plate (`0.24 mm`, NO supports — **disable front flow-cal line!**)
- [ ] **1×** [`01_Base_Plate_x1__PRINT_FLAT_CRADLE_UP_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/01_Base_Plate_x1__PRINT_FLAT_CRADLE_UP_NO_SUPPORTS.step) — `4 walls, 35% gyroid` (`246 × 242 mm`)

### Plate 3B — Base Side Rails & Inner Fixed Pivot Blocks (`0.24 mm`, NO supports)
- [ ] **1×** [`06_Base_Side_Rail_L_x1__PRINT_FLAT_INNER_WALL_DOWN_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/06_Base_Side_Rail_L_x1__PRINT_FLAT_INNER_WALL_DOWN_NO_SUPPORTS.step) — `4 walls, 40% gyroid`
- [ ] **1×** [`06_Base_Side_Rail_R_x1__PRINT_FLAT_INNER_WALL_DOWN_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/06_Base_Side_Rail_R_x1__PRINT_FLAT_INNER_WALL_DOWN_NO_SUPPORTS.step) — `4 walls, 40% gyroid`
- [ ] **2×** [`06b_Fixed_Pivot_Inner_Block_x2__PRINT_FLAT_OUTER_WALL_DOWN_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/06b_Fixed_Pivot_Inner_Block_x2__PRINT_FLAT_OUTER_WALL_DOWN_NO_SUPPORTS.step) — `4 walls, 40% gyroid`

> **Stage 3 Milestone:** Bolt everything from Stages 2 & 3 onto `01_Base_Plate` using uniform `M5×16` bolts + M5 nuts! You can wire your NEMA 23 + TB6600 + Arduino Uno now and verify smooth leadscrew travel before printing the upper half.

---

## Stage 4 — Scissor Lift Arms, Bushings, Shims & Pinch Collars

### Plates 4A & 4B — Scissor Arms (`0.24 mm`, NO supports — **4 arms per plate × 2 plates = 8 arms**)
- [ ] **8×** [`08_Scissor_Arm_180mm_x8__PRINT_FLAT_ON_SIDE_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/08_Scissor_Arm_180mm_x8__PRINT_FLAT_ON_SIDE_NO_SUPPORTS.step) — `4–5 walls, 40% gyroid` *(optional: print 1 arm first to verify smooth pivot fit on your `Ø8×200 mm` rod; lightly hand-ream with an `8 mm` drill bit + dry lube if snug)*

### Plate 4C — Remaining Pinch Collars, Alignment Bushings & Roller Shims (`0.20 mm`, NO supports)
- [ ] **7× (remaining, 8 total)** [`09c_StubPin_Pinch_Collar_M3x12_x8__PRINT_FLAT_SIDE_DOWN_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/09c_StubPin_Pinch_Collar_M3x12_x8__PRINT_FLAT_SIDE_DOWN_NO_SUPPORTS.step) — `4 walls, 100% solid`
- [ ] **4×** [`09b_Alignment_Bushing_14.5mm_x4__PRINT_UPRIGHT_END_DOWN_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/09b_Alignment_Bushing_14.5mm_x4__PRINT_UPRIGHT_END_DOWN_NO_SUPPORTS.step) — `3 walls, 100% solid`
- [ ] **2×** [`09e_Roller_Inner_Shim_2.0mm_x2__PRINT_FLAT_RING_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/09e_Roller_Inner_Shim_2.0mm_x2__PRINT_FLAT_RING_NO_SUPPORTS.step) — `100% solid`

### Plate 4D — Anti-Wear Arm Spacer Washers (**Switch to PLAIN PETG or PLA!** `0.20 mm`, NO supports)
- [ ] **8×** [`09_Spacer_Washer_1.5mm_x8__PRINT_FLAT_RING_PLAIN_PETG_OR_NYLON_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/09_Spacer_Washer_1.5mm_x8__PRINT_FLAT_RING_PLAIN_PETG_OR_NYLON_NO_SUPPORTS.step) — `100% solid` *(plain PETG/PLA avoids carbon-fiber-on-carbon-fiber rubbing between crossed scissor arms)*

---

## Stage 5 — Top Platform & `608-2RS` Roller Bridge

### Plate 5A — Top Roller Bridge (`0.24 mm`, NO supports)
- [ ] **1×** [`11_Top_Roller_Bridge_x1__PRINT_FLAT_ON_SIDE_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/11_Top_Roller_Bridge_x1__PRINT_FLAT_ON_SIDE_NO_SUPPORTS.step) — `4 walls, 45% gyroid` *(test-fit `2× Ø8×70 mm` pins + `2× 09e` shims + `2× 608-2RS` rollers)*

### Plate 5B — Top Platform Chassis (`0.24 mm`, NO supports — **disable front flow-cal line!**)
- [ ] **1×** [`10_Top_Platform_Chassis_x1__PRINT_UPSIDE_DOWN_DECK_ON_BED_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/10_Top_Platform_Chassis_x1__PRINT_UPSIDE_DOWN_DECK_ON_BED_NO_SUPPORTS.step) — `4 walls, 35% gyroid` (`246 × 204 mm`)

> **Stage 5 Milestone:** Assemble the 2-stage scissor pantograph (`4× Ø8×200` cross-shafts + `8×` steel collars, `8× Ø8×70` dowel pins + `8×` `09c` pinch collars, `11_Top_Roller_Bridge` + `2× 608-2RS` rollers), mount the inverted NEMA 17 (`4× M3×12`), and bolt the Stage 1 Lazy Susan + your **already-printed `15_LS_Geared_Rotor_55T`** onto `10_Top_Platform_Chassis` (`6× M4×20`).

---

## Stage 6 — Monitor Neck, VESA Plate & Desk C-Clamps *(Final Plates!)*

### Plate 6A — Adjustable VESA 75/100 Plate (`0.24 mm`, NO supports)
- [ ] **1×** [`19_VESA_75_100_Plate_x1__PRINT_FLAT_CBORES_UP_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/19_VESA_75_100_Plate_x1__PRINT_FLAT_CBORES_UP_NO_SUPPORTS.step) — `4 walls, 45% gyroid`
  *(Test-fit `4× M4×20` directly onto the back of your monitor; add 1× M4 flat washer per screw if your monitor has shallow `5–6 mm` VESA holes.)*

### Plate 6B — Monitor Neck Column (`0.24 mm` — **ONLY part needing Tree Supports, buildplate only!**)
- [ ] **1×** [`18_Monitor_Neck_Column_x1__PRINT_ON_SIDE_TREE_SUPPORTS.step`](Sunflower_RevF_Print_Parts/18_Monitor_Neck_Column_x1__PRINT_ON_SIDE_TREE_SUPPORTS.step) — `4 walls, 45% gyroid`, **Tree Supports (On Build Plate Only)**
  *(Bolts to your already-printed Rotor with `6× M5×16` + M5 nuts, and holds `19_VESA_75_100_Plate` at any of 5 height positions with `4× M5×16` + M5 nuts.)*

### Plate 6C — Desk C-Clamp Brackets & Remaining Clamp Parts (`0.20 mm`, NO supports)
- [ ] **2×** [`20_Desk_C_Clamp_Bracket_x2__PRINT_FLAT_ON_SIDE_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/20_Desk_C_Clamp_Bracket_x2__PRINT_FLAT_ON_SIDE_NO_SUPPORTS.step) — `5 walls, 45% gyroid`
- [ ] **1× (2nd copy)** [`20b_Clamp_Printed_Nut_Tr20x4_x2__PRINT_FLAT_THREADS_VERTICAL_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/20b_Clamp_Printed_Nut_Tr20x4_x2__PRINT_FLAT_THREADS_VERTICAL_NO_SUPPORTS.step) — `4 walls, 100% solid`
- [ ] **1× (2nd copy)** [`21_Clamp_Thumb_Screw_Tr20x4_x2__PRINT_UPRIGHT_KNOB_ON_BED_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/21_Clamp_Thumb_Screw_Tr20x4_x2__PRINT_UPRIGHT_KNOB_ON_BED_NO_SUPPORTS.step) — `5 walls, 40% gyroid`
- [ ] **2×** [`22_Clamp_Pressure_Pad_x2__PRINT_UPSIDE_DOWN_POCKET_UP_NO_SUPPORTS.step`](Sunflower_RevF_Print_Parts/22_Clamp_Pressure_Pad_x2__PRINT_UPSIDE_DOWN_POCKET_UP_NO_SUPPORTS.step) — `4 walls, 40% gyroid`

> **Final Clamp Assembly:** Drop `20b_Clamp_Printed_Nut` into the hex pocket on top of each C-clamp bottom jaw, bolt both C-clamps to the rear of `01_Base_Plate` with `4× M5×16` + M5 nuts, thread `21_Clamp_Thumb_Screw` up from below, and rest `22_Clamp_Pressure_Pad` on top of the `Ø12 mm` swivel tip!

---

## Quick Totals Reference

- **Unique Parts:** 28 total (**1 already printed**, 27 remaining to print)
- **Total Printed Pieces:** 55 pieces (54 remaining)
- **Supports Needed:** Only **1** part (`18_Monitor_Neck_Column` — buildplate-only Tree Supports)
- **Shopping List & Screw Map:** See [`MASTER_SHOPPING_LIST.md`](MASTER_SHOPPING_LIST.md)
