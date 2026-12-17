# Sunflower RevF v6 — Complete Parts Glossary & Step-by-Step Testing Guide

This guide explains **what every single 3D-printed and Amazon-purchased part does**, **how to inspect and test each part individually**, and **how to test the full mechanical + electrical system safely** before mounting a real monitor.

Related guides:
- [`MASTER_SHOPPING_LIST.md`](MASTER_SHOPPING_LIST.md) — Verified 100% Amazon links, prices, and 4-screw assembly map
- [`PRINT_ORDER_README.md`](PRINT_ORDER_README.md) — 6-stage plate-by-plate print order
- [`README.md`](README.md) — First-principles physics & dimension derivations

---

## Part 1 — What Every 3D-Printed Part Is & How to Test It (28 Unique Parts)

> **Golden Rule for PETG-CF:** PETG-CF is stiff and strong, not stretchy. **Never hammer bearings or rods into tight bores.** If a bore feels too tight, lightly deburr the elephant's foot with a craft knife or hand-ream `Ø8.2 mm` pivot holes with an `8 mm` drill bit by hand.

### A. Base Structure & Linear Lift Drive (`01` – `07`)

| Part | Qty | What It Is & What It Does | How to Test Right After Printing |
| --- | :---: | --- | --- |
| **`01_Base_Plate`** | 1× | `246 × 242 × 10 mm` main foundation resting on the desk. Holds the recessed NEMA 23 cradle and has 26 uniform `M5×16` underside counterbored mounting holes. | Place flat on desk — verify zero corner warp/rocking. Drop an `M5×16` bolt through several underside counterbores: the `5.0 mm` socket head must sit slightly **below** the bottom surface so it never scratches the desk. |
| **`02_NEMA23_Motor_Mount`** | 1× | Rigid bridge housing that holds the NEMA 23 lift stepper coaxial with the leadscrew at `Z = 35 mm`. | Slide NEMA 23 pilot boss (`Ø38.1 mm`) into the faceplate recess — should seat flat against the faceplate. Bolt with `4× M5×16` + M5 washers/nuts (heads sit in `+X` counterbores). Slide `4× M5` nuts into the lower side slots and confirm `M5×16` threads smoothly from underneath `01_Base_Plate`. |
| **`03_Left_Rod_Support`** | 1× | Straddles the `Ø19 mm` flexible coupler and anchors the left ends of both `Ø8×150 mm` hardened linear rails. | Insert both `Ø8×150 mm` rods into the blind bores (they should seat `8.5 mm` deep without forcing). Drop `2× M3` nuts into the upper `-X` side slots and verify `2× M3×12` screws reach and lightly lock onto the top of the steel rods. |
| **`04_Right_Thrust_Bearing_Block`** | 1× | Absorbs **100% of the upward lifting thrust** (~780 N) through a `5 mm` solid internal wall separating the `F8-16M` thrust bearing (left) and `608-2RS` radial bearing (right), and anchors the right ends of both `Ø8×150 mm` rods. | Hand-press `608-2RS` into the `+X` pocket (flush, snug) and verify `F8-16M` drops cleanly into the `-X` pocket with slight radial clearance. Verify `4× M5` nuts drop fully into the `-X` hex pockets (`9.5 mm` deep) and `2× Ø8×150 mm` rods seat `9.5 mm` into their blind bores. |
| **`05_Right_Bearing_End_Cap`** | 1× | `4 mm` retainer plate that locks the `608-2RS` outer race inside `04` while letting the un-cut `200 mm` `Tr8×2` leadscrew exit cleanly out the right. | Bolt to `04` with `4× M5×16` — bolt tips must engage 100% of the M5 nuts without sticking out past the `-X` face of `04`. Confirm `608-2RS` spins freely when clamped. |
| **`06_Base_Side_Rail_L` & `R`** | 1× ea | Heavy `14 mm` side walls that hold the bottom fixed scissor pins (`Ø8.2` hole) and guide the bottom sliding scissor pins (`72 mm` horizontal slot). | Slide an `Ø8×70 mm` dowel pin along the full `72 mm` slot — must glide smoothly end-to-end with zero snagging. Drop `4× M5` nuts per rail into the top lug hex pockets. |
| **`06b_Fixed_Pivot_Inner_Block`** | 2× | Inner half of the bottom fixed double-shear pin support (`Y = ±[39..55]`). Contains a **blind `Ø8.2 mm` bore** stopping at `Y = ±41 mm` (`2 mm` solid back wall) so the `Ø8×70 mm` dowel pin cannot push inward. | Insert an `Ø8×70 mm` dowel pin from the outer face until it bottoms cleanly `14 mm` deep against the solid inner wall. Check `2× M5` nuts slide into the inner side slots. |
| **`07_Base_Drive_Carriage`** | 1× | Moving heart of the lift: carries `2× LM8LUU` linear bearings, the `Tr8×2` brass nut, and a U-shaped double-shear clevis yoke straddling both lower scissor drive arms. | **1)** Hand-press both `LM8LUU` bearings in (firm slip/press fit; never crack the `3.35 mm` outer wall). **2)** Mount `Tr8×2` brass nut **with its 10 mm barrel pointing left (`-X`)** and bolt with `4× M3×12` into the 4 captive M3 pockets behind the flange. **3)** Confirm `Ø8×70 mm` dowel pin slides smoothly through both outer & inner yoke ears and bottoms cleanly against the blind inner stop. |

### B. Scissor Pantograph, Spacers, Pinch Collars & Top Roller Guide (`08` – `11`)

| Part | Qty | What It Is & What It Does | How to Test Right After Printing |
| --- | :---: | --- | --- |
| **`08_Scissor_Arm_180mm`** | 8× | `12 × 30 mm` rounded links forming the 2-stage coupled pantograph (`180 mm` center-to-center). | Stack all 8 arms on top of each other and slide `Ø8×200 mm` rods through all 3 hole columns simultaneously — all 3 rods must pass cleanly through the full stack with smooth rotation (no wobble, no binding). Hand-ream with `8 mm` drill bit + spray dry lube if stiff. |
| **`09_Spacer_Washer_1.5mm`** | 8× | Plain PETG/PLA anti-wear washers separating the crossed inner & outer scissor arms on the 4 cross-shafts. | Verify thickness is `~1.5 mm` and `Ø8 mm` rod spins freely inside the `Ø8.4 mm` bore. |
| **`09b_Alignment_Bushing_14.5mm`** | 4× | Fills the unused arm lane on `BotFix` (L/R) and `TopFix` (L/R) so arms cannot drift sideways. | Verify `Ø8×70 mm` dowel pin slides cleanly through the bore without dragging. |
| **`09c_StubPin_Pinch_Collar_M3x12`** | 8× | Split clamp collars sitting on the exposed `11.5 mm` outer ends of all `8× Ø8×70 mm` dowel stub pins, preventing pins from backing out of the rails. | Drop `1× M3` nut into the hex pocket, slip onto an `Ø8×70 mm` dowel pin, and tighten `1× M3×12` until snug. Pull firmly on the collar by hand — it must NOT slip along the steel pin! |
| **`09e_Roller_Inner_Shim_2.0mm`** | 2× | Tiny `Ø12 × 1.8 mm` inner-race shims at `TopSld` (L/R) that keep the outer race of the `608-2RS` top rollers from rubbing against `Arm_S2_Outer`. | Hold against a `608-2RS` bearing — verify `Ø12 mm` touches ONLY the inner metal ring, never the rubber seal or outer ring. |
| **`10_Top_Platform_Chassis`** | 1× | Upper deck supporting the Lazy Susan, inverted NEMA 17 pan stepper, top fixed pivots, and integrated flat upper tracks for the `2× 608-2RS` top scissor rollers. | **1)** Verify lower `6810-2RS` hand-presses cleanly into the `Ø65.25 mm` bore and `12_LS_Bottom_Retainer_Ring` sits flush in the underside pocket. **2)** Verify `2× 608-2RS` bearings roll smoothly along the flat inner upper tracks while their `Ø8×70 mm` pins glide freely in the outer `8.4 mm` capture slots. **3)** Bolt inverted NEMA 17 using `4× M3×12` (confirm screws stop before bottoming out inside the motor). |
| **`11_Top_Roller_Bridge`** | 1× | Rigid `22 × 22 × 139 mm` PETG-CF tie-bar coupling the Left & Right `TopSld` `Ø8×70 mm` dowel pins in double shear (replaces top linear rails & top `LM8LUU` bearings!). | Insert `2× Ø8×70 mm` dowel pins from both ends until they bottom `28.5 mm` deep — pins must be straight, coaxial, and snug with zero play. |

### C. Motorized Lazy Susan & Pan Gear Train (`12` – `17`)

| Part | Qty | What It Is & What It Does | How to Test Right After Printing |
| --- | :---: | --- | --- |
| **`12_LS_Bottom_Retainer_Ring`** | 1× | Flush underside clamping ring capturing the lower `6810-2RS` outer race beneath `10_Top_Platform_Chassis`. | Verify it drops flush into the underside `Ø85.5 mm` pocket of `10_Top_Platform_Chassis` and all `6× M4×20` holes align with `13`. |
| **`13_LS_Stator_Housing`** | 1× | Stationary outer housing holding both `6810-2RS` bearings `13 mm` apart with a positive `6 mm` shoulder so the monitor never rocks. | Hand-press upper `6810-2RS` into top pocket and drop `6× M4` nuts into the tangential top hex pockets (must sit below the `Z_rel = 14 mm` top rim with zero bearing clash). |
| **`14_LS_Inner_Spacer_Sleeve`** | 1× | Precision `6.0 mm` ring separating the two `6810-2RS` inner races under axial preload. | Slide onto your already-printed Rotor shaft (`Ø49.8 mm`) — must slip freely without catching, and touch ONLY the inner bearing races. |
| **`15_LS_Geared_Rotor_55T`** *(Already Printed!)* | 1× | Rotating turntable with integral `55T` `m=2.0` spur gear skirt, `0.6 mm` preload-shortened shaft, `6× M5` underside neck nut pockets, and `4× M4` top keeper nut pockets. | Confirm `6× M5` nuts drop flush into underside pockets and `4× M4` nuts drop flush into top pockets. *(100% unchanged from RevF v5.)* |
| **`16_LS_Axial_Keeper_Plate`** | 1× | Clamps the `6810-2RS` inner races against `15_LS_Geared_Rotor_55T` via `4× M4×35` + M4 washers so there is **zero** vertical play or screen wobble. | Bolt the full Lazy Susan dry-stack (`12` + `13` + `2× 6810-2RS` + `14` + `15` + `16`) together on your desk. Tighten `4× M4×35` firmly — rotor must spin smoothly by hand with **zero axial rattle** and **zero plastic-on-plastic rubbing** (`1.0 mm` visible gap between stator & rotor). |
| **`17_Pan_Pinion_15T`** | 1× | `15T` `m=2.0` involute drive gear (`3.67:1` torque boost) with `Ø23.6 mm` hub and captive M3 nut lock for the NEMA 17 D-shaft. | Slide onto NEMA 17 `Ø5 mm` D-shaft, drop `1× M3` nut into hub slot, tighten `1× M3×12` flat onto the D-flat, and try twisting the gear by hand — zero slip. Roll teeth against `15_LS_Geared_Rotor_55T` — smooth mesh with slight (`~0.2 mm`) backlash and zero binding. |

### D. Monitor Neck, Adjustable VESA Mount & Printed Desk C-Clamps (`18` – `22`)

| Part | Qty | What It Is & What It Does | How to Test Right After Printing |
| --- | :---: | --- | --- |
| **`18_Monitor_Neck_Column`** | 1× | Continuous-fiber side-printed hollow riser column with `28 mm` rear gusset, rear cable exit port, and 7 pairs of side-entry M5 slots for 5 VESA height positions. | Clean buildplate Tree Supports cleanly off the base flange. Test-bolt onto your already-printed `15_LS_Geared_Rotor_55T` with `6× M5×16` — bolt tips must stop **flush** at the rotor underside (never poking into the `1 mm` air gap!). Slide `4× M5` nuts into your chosen VESA height pair (`Pos 4` = slots 4 & 6 is default for 27" monitors). |
| **`19_VESA_75_100_Plate`** | 1× | `130 × 130 × 12.5 mm` VESA 75×75 & 100×100 bracket (`4× M5×16` to neck, `4× M4×20` to monitor). | **Before mounting the monitor on the arm:** hold `19` against the back of your monitor and hand-thread all `4× M4×20` screws. If any screw bottoms out before the plate is snug, add `1–2× M4` flat washers (included in `B0D6347484`) under the screw heads! |
| **`20_Desk_C_Clamp_Bracket`** | 2× | Bolt-on rear C-clamp frame (`36 mm` wide, `R6` stress-relief inner fillet, `58 mm` raw jaw opening). | Bolt to `01_Base_Plate` rear using `2× M5×16` per clamp — M5 nuts must sit flush inside the top foot hex pockets. |
| **`20b_Clamp_Printed_Nut_Tr20x4`** | 2× | Drop-in `28 mm` AF captive PETG-CF nut printed flat so its `45°` `Tr20×4` internal threads are 100% vertical. | Drop straight into the hex pocket on top of the `20_Desk_C_Clamp_Bracket` bottom jaw — should seat snugly without falling through the `Ø20.8 mm` bore. |
| **`21_Clamp_Thumb_Screw_Tr20x4`** | 2× | Integrated 6-lobe hand knob + `70 mm` `Tr20×4` vertical threaded shaft + `Ø12 mm` swivel tip. | Thread up through `20` + `20b` — must spin smoothly by hand across the entire `70 mm` stroke. Clamp onto a scrap board or desk edge and tighten firmly by hand; verify zero thread skipping and rock-solid grip. |
| **`22_Clamp_Pressure_Pad`** | 2× | `Ø34 × 10 mm` non-marring swivel pad sitting loosely on top of `21`'s `Ø12 mm` tip. | Place onto `21`'s top swivel tip — pad should spin freely while clamping so it never scuffs the underside of your desk. |

---

## Part 2 — What Every Purchased Amazon Part Is & How to Test It (On Arrival!)

Inspect and bench-test your Amazon packages **before assembling them into printed parts** so any DOA item is caught immediately!

### Motors, Drivers & Power Supply
1. **NEMA 23 Lift Stepper (`B00PNEPF5I`, `23HS22-2804S`, `1.24 N·m`, `2.8 A`, `Ø6.35 mm` shaft)** & **NEMA 17 Pan Stepper (`B0B38GX54H`, `17HE15-1504S`, `0.42 N·m`, `1.5 A`, `Ø5 mm` D-shaft)**
   - *Role:* NEMA 23 turns the `Tr8×2` leadscrew to lift the monitor; inverted NEMA 17 turns the `15T` pinion to pan left/right.
   - *Bench Test (Unpowered):* Spin shafts by hand — you should feel crisp, uniform magnetic detents with no gritty grinding. Measure shaft diameters (`6.35 mm` and `5.0 mm`). To identify coil pairs (`A+/A-` and `B+/B-`), touch any two motor wires together and spin the shaft: **if the shaft suddenly gets noticeably harder to turn, those two wires are a coil pair!** *(Note: `17HE15-1504S` sometimes has the middle two connector pins swapped — the wire-short test guarantees you wire `A+/A-` & `B+/B-` right the first time!)*
2. **2× TB6600 Stepper Motor Drivers (`B0H2HF1GKX`)**
   - *Role:* Takes `5 V` `STEP`/`DIR`/`ENA` logic pulses from your Arduino Uno and delivers regulated high-current `24 V` chopped drive to each stepper.
   - *DIP Switch Setup BEFORE First Power-On:*
     - **Microstepping (`S1–S3`):** Set **1/8 microstep** (1600 steps/rev — smooth, quiet, strong torque; check the table printed on the side of the TB6600 case).
     - **Current Limit (`S4–S6`):**
       - **NEMA 23 driver:** Set to **`2.5 A` or `2.8 A` peak** (start at `2.0–2.5 A` during bench testing so the motor stays cool!).
       - **NEMA 17 driver:** Set to **`1.5 A` peak** (NEVER set NEMA 17 to 2.8 A or it will overheat!).
3. **24 V Power Supply — Mean Well `LRS-75-24` (`B019GYOHGI`, `24 V 3.2 A`) or Sealed `24 V 3 A` Brick (`B0FQK3ZZLW`/`B07TB3L72F` + `B0CR8TZ41W`)**
   - *Role:* Powers both TB6600 drivers (`VCC` & `GND` — **NEVER connect 24 V to the Arduino Uno!** Power the Arduino from your PC's USB cable!).
   - *Bench Test:* Before connecting the TB6600 drivers, plug in the PSU and check the green LED + verify **`24.0 V DC`** polarity (`+V` red, `-V` black) with a multimeter if available (double-check markings visually on the screw terminals — reverse polarity instantly destroys a TB6600!).
   - *Safety Note (Mean Well `LRS-75-24`):* Verify the **115V / 230V side slide switch** is set to **`115V`** (for US outlets!) BEFORE plugging it in, and wire AC `L` (black/hot), `N` (white/neutral), `⏚` (green/ground) cleanly with no stray copper strands.

### Leadscrew, Coupler, Shafts, Pins, Bearings & Lube
4. **`Tr8×2` Single-Start Leadscrew (`200 mm`) + Brass Nut (`B07R4S9XLV`)**
   - *Role:* Converts NEMA 23 rotation into linear horizontal force (`780 N`) to lift the scissor. **MUST be single-start (`2 mm` lead) so the monitor self-locks when powered off!**
   - *CRITICAL Arrival Test:* Look straight at the cut end of the leadscrew — count how many thread spirals start at the tip. **There must be ONLY 1 spiral start** (and turning the brass nut `1 full 360° turn` must advance it by **`2.0 mm`**, NOT `8.0 mm`!). If it moves `8 mm` per turn, return it — a 4-start `T8×8` will back-drive and drop the monitor!
5. **Flexible Beam Coupler `6.35→8 mm` (`B0FN7849B7`)**
   - *Role:* Links the `6.35 mm` NEMA 23 shaft to the `8 mm` `Tr8×2` leadscrew while forgiving small alignment offsets.
   - *Test:* Confirm one bore fits the NEMA 23 shaft (`6.35 mm`) and the other fits the `Tr8×2` leadscrew (`8.0 mm`), and that all set screws tighten cleanly.
6. **Hardened Shafts (`2× Ø8×150` `B0BNL57QGL`, `4× Ø8×200` `B0D2BJ5F38`) & `10× Ø8×70` Dowel Pins (`B0F5HFTHTQ`)**
   - *Role:* `150 mm` rods = base linear rails; `200 mm` rods = 4 scissor cross-shafts; `70 mm` dowel pins = 8 double-shear stub pins.
   - *Test:* Roll each `150 mm` and `200 mm` rod across a flat glass/desk surface — confirm zero bend/wobble. Slide an `LM8LUU` bearing over both `150 mm` rods to confirm butter-smooth gliding.
7. **`10× 8 mm` Steel Shaft Collars (`B0CQ2S44S4`)**
   - *Role:* `1×` takes full lifting thrust on the `Tr8×2` leadscrew against `F8-16M`; `1×` acts as right leadscrew end stop; `8×` retain the ends of the `4× Ø8×200 mm` scissor cross-shafts.
   - *Test:* Confirm OD `<= 14 mm`, width `<= 7 mm`, and set screw threads smoothly onto both the `Tr8×2` screw and `Ø8×200` rods.
8. **All Bearings: `LM8LUU` (`B0G59NXMK7`), `6810-2RS` (`B082PXZLJT`), `F8-16M` (`B07PMRH7NJ`), `608-2RS` (`B0CX8CDL7D`)**
   - *Test:* Spin every bearing by hand — should feel smooth with zero crunching. Check `F8-16M` comes as 3 stacked pieces (two grooved steel washers + center brass ball cage — keep the grooved sides facing the balls!).
9. **Dry Film Lube (`B00R18XU7E`)**
   - *Role:* Lubricates the `Tr8×2` leadscrew, `Ø8×150` linear rods, and `Ø8` scissor arm bores **without** dropping thread friction too low (never use heavy wet grease on `Tr8×2`!).
   - *Test:* Apply a light coat and let dry `2–3 minutes` before assembly — surface should feel dry and slick, not oily.

### Limit Switches, Wiring & Uniform 4-Screw Fasteners
10. **Micro Limit Switches (`B07X142VGC`), Dupont Jumpers (`B01EV70C78`), 18 AWG OFC Wire (`B0D12T5SX3`)**
    - *Role:* `2×` roller limit switches act as LOW and HIGH hardware safety endstops so the carriage can never crash into `03_Left_Rod_Support` or the `M8` thrust collar. Dupont jumpers carry `5 V` logic (`Arduino ↔ TB6600` & limit switches); 18 AWG wire carries `24 V` power (`PSU → 2× TB6600`).
    - *Test:* Click each limit switch roller and listen for a crisp metallic snap. Wire switches using `COM` + `NC` (normally closed — safest, fails safe if a wire breaks!) or `COM` + `NO` with Arduino `INPUT_PULLUP` and verify state flips in Serial Monitor.
11. **Uniform 4-Screw Fastener Packs (`B0D6347484`, `B0GCSLRYPJ`, `B0CQMHZKBN`, `B0F1XY4QPQ`)**
    - *Test on Arrival:* Separate and label 4 small cups/bags immediately: **`M3×12` (19 needed)**, **`M4×20` (10 needed)**, **`M4×35` (4 needed)**, and **`M5×16` (42 needed)**, plus matching M3/M4/M5 nuts & washers. Verify counts match [`MASTER_SHOPPING_LIST.md`](MASTER_SHOPPING_LIST.md) Section 6.

---

## Part 3 — 5-Step System Integration & Safety Test Plan *(Before Mounting a Real Monitor!)*

Follow these 5 tests in order. **Never mount a real monitor until Test 5 passes!**

### Test 1 — Unpowered Base Linear Drive Hand-Spin Test
1. Assemble the complete base (`01`–`07`, `2× Ø8×150` rods, `2× LM8LUU`, `Tr8×2` + brass nut, `F8-16M`, `608-2RS`, thrust collar, coupler, NEMA 23). **Leave NEMA 23 unplugged.**
2. Spray dry lube on the `Tr8×2` leadscrew and `Ø8×150` rods.
3. Turn the flexible coupler **by hand** from LOW (`X ≈ +69 mm`, `2.6 mm` before thrust collar) all the way to HIGH (`X ≈ +1 mm`, `8.2 mm` clear of `03_Left_Rod_Support`).
4. **PASS Criteria:** Smooth, uniform finger torque across the entire `68 mm` stroke with **zero tight spots or binding**.

### Test 2 — Unpowered Full Scissor + Top Roller + Lazy Susan Motion Test
1. Assemble the 2-stage scissor arms (`08`), `4× Ø8×200` cross-shafts + `8×` steel collars, `8× Ø8×70` dowel pins + `8×` `09c` pinch collars, `11_Top_Roller_Bridge` + `2× 608-2RS` rollers, `10_Top_Platform_Chassis`, and the Lazy Susan (`12`–`17` + NEMA 17 unplugged).
2. Turn the base coupler by hand to raise and lower the platform across its full `185 mm` travel (`17.8°` to `55.0°`).
3. Rotate `15_LS_Geared_Rotor_55T` through `±120°` by hand (with NEMA 17 unplugged).
4. **PASS Criteria:**
   - Top `608-2RS` bearings roll smoothly on the upper tracks with zero jerky sticking.
   - `0` parts rub or collide anywhere from LOW to HIGH.
   - Lazy Susan rotates smoothly with zero vertical wobble when you rock the neck flange forward/back by hand.

### Test 3 — Electronics Bench Test (Motors Uncoupled / Low Speed First!)
1. Wire `24 V` PSU → `2× TB6600` (`VCC`/`GND`) with **18 AWG wire**, double-checking polarity and TB6600 DIP current settings (`2.5 A` NEMA 23, `1.5 A` NEMA 17, `1/8` microstep).
2. Wire Arduino Uno `5 V` `STEP`/`DIR`/`ENA` → both TB6600 drivers using Dupont jumpers, and wire both LOW/HIGH limit switches to digital input pins (`INPUT_PULLUP`).
3. **First power-on:** Power on `24 V` PSU and watch/smell/listen for 10 seconds — drivers should sit silent with power LEDs lit and motors lightly locked (warm to the touch after a few minutes, never too hot to hold).
4. Jog NEMA 17 slowly (`±30°`) and NEMA 23 slowly (`±5 mm`) via Arduino serial commands:
   - Verify **direction** matches your code (`+lift` moves carriage toward `-X` / UP; `-lift` moves toward `+X` / DOWN).
   - Tap each limit switch **with your finger** while jogging slowly — motor MUST stop immediately!

### Test 4 — Unloaded Full-Range Homing & Self-Lock Check
1. Clamp the base securely to your desk using both printed Desk C-Clamps (`20`–`22`).
2. Run a full slow cycle from LOW limit switch to HIGH limit switch and back (`~68 mm` carriage stroke = `34` leadscrew revolutions = `185 mm` vertical lift), and pan `±90°`.
3. **Self-Lock Safety Check:** Stop halfway up and **unplug the 24 V power supply**. Push firmly straight DOWN on the top platform by hand (`~10–15 lbs`).
4. **PASS Criteria:** The `Tr8×2` leadscrew MUST hold rock-solid and **must NOT back-drive or creep downward**!

### Test 5 — Dummy 5 kg Load Test *(MANDATORY Before Mounting Your Real Monitor!)*
1. Bolt `18_Monitor_Neck_Column` + `19_VESA_75_100_Plate` onto your Rotor.
2. Strap or hang **`5.0 kg` (~11 lbs)** of textbooks, dumbbells, or water bottles tightly against the front of `19_VESA_75_100_Plate` (simulating a full 27" monitor + forward CG offset!).
3. Cycle the lift **5 full times** from LOW (`17.8°`) to HIGH (`55.0°`) and pan `±60°` while watching every joint closely:
   - Check that NEMA 23 lifts cleanly from LOW (`17.8°`, hardest angle!) without skipping steps or stalling.
   - Check that NEMA 17 pans smoothly with zero gear tooth skipping.
   - **Unplug 24 V power at mid-height** and leave the `5 kg` dummy load sitting for **10 minutes** — verify zero downward creep, zero neck flex/cracking, and zero C-clamp slip!
4. Only after Test 5 passes cleanly: mount your real monitor (using VESA Pos 1–5 so the bottom bezel clears the neck flange by at least `3.5 mm` at LOW), route power/HDMI/DP cables with slack through the rear neck cable exit port, and connect `monitor_arm.py` for live face tracking!
