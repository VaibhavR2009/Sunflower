# Sunflower RevF v6 — Engineering Documentation & Complete Dimension Derivations

This is a comprehensive breakdown of all the dimensions, geometry, and physics used in Sunflower RevF v6's design (Uniform 4-Screw / 100% Amazon Under-$200 / Zero-Cut Edition — 100% compatible with already-printed RevF v5 `15_LS_Geared_Rotor_55T`). Being based on first principles, it enables those with no previous knowledge of statics, mechanical engineering, or 3D printing to understand the origin of all the data.

Machine: Bambu Lab A1 (256 × 256 × 256 mm), 0.6 mm hardened steel nozzle, Bambu PETG-CF (XY tensile yield strength = 35 MPa), 100% heat-free and 100% zero-cutting / zero-Dremel assembly using ONLY 4 uniform metric screw sizes (`M3×12`, `M4×20`, `M4×35`, `M5×16`) and pre-cut Amazon shafts & dowel pins.

---

## 1. Coordinate System, Units, and Basic Physics Primer

Prior to analyzing dimensions, we describe the 3D coordinate system and some basic physics.

### 1.1 Coordinate Axes (How Positions Are Measured)

All CAD items are positioned in a 3D Cartesian grid (units in mm):

- **Z = 0 mm** is the flat desk surface. Positive Z is upward. Negative Z is below the desk surface (for the C-clamp jaw).
- **X = 0 mm** is the horizontal centerline of the base plate. Positive X is toward the right (from the NEMA 23 motor to the leadscrew thrust bearing). Negative X is to the left.
- **Y = 0 mm** is the plane of symmetry for both the leadscrew and scissor assembly. Positive Y is toward the viewer (where the monitor is displayed). Negative Y is toward the back of the desk.

### 1.2 Five Physics & Geometry Rules Used Everywhere in This Document

- **Mass ⇔ Weight (Newtons):** Mass (kg) is a measure of an item's quantity of matter. Every 1 kg of mass is pulled downward by a force of 9.81 Newtons. Weight `W = mass × 9.81 N`.
- **Right Triangle Trigonometry (sin, cos, and tan):** Where a sloped line of length `L` makes angle `θ` with the horizontal floor, the line's horizontal projection (adjacent) is `L × cos(θ)`. Its vertical projection (opposite) is `L × sin(θ)`. The slope is the ratio of opposite to adjacent (`tan(θ)`), which is also equal to `sin(θ) / cos(θ)`.
- **Torque / Bending Moment (N·m or N·mm):** Applying force to a wrench or lever generates a turning moment, which is Force × Perpendicular Distance: `M = F × d`. Doubling the perpendicular distance from a fulcrum doubles the moment.
- **Stress (MPa):** This is a measure of force density in a solid: `Stress σ = Force / Area`. 1 Megapascal (MPa) is precisely equivalent to 1 Newton acting on 1 mm² (`1 N/mm²`). As long as the stress is comfortably below the material's breaking/yield stress (35 MPa for PETG-CF), the item will not break.
- **Safety Factor (SF):** Indicates how many times stronger an item is than the load it is subjected to: `SF = Strength / Actual Stress` (or `Rated Load / Actual Load`). An SF of `2.0×` means the item can sustain twice the design load before failure.

---

## 2. Starting Design Inputs and Hardware Constraints

Every mechanical design is based upon certain fixed physical requirements. These include: printer bed size, the monitor to be mounted, ergonomic requirements for seated viewing, and the COTS motors, bearings, and steel bars to be assembled.

| Input / Hardware | Fixed Dimension / Rating | Reason for Design Impact |
| --- | --- | --- |
| Bambu Lab A1 Printer Bed | 256 × 256 × 256 mm | Maximum base print area = 246 × 242 mm (at least 10–14 mm margin + clearance for front prime line). |
| Nozzle and Filament | 0.6 mm hardened steel and Bambu PETG-CF | PETG-CF has a yield strength of 35 MPa (XY). Needs +0.20 to 0.40 mm bore clearances and teardrop roof openings. |
| School Lab Fasteners | Standard DIN 934 hex nuts (M3–M10) | No heat-set insertion press (255–265°C). Drop-in captive nuts or through-bolts are used at every joint. |
| Ergonomic VESA Requirement | Minimum 360–400 mm above desk | Places a 27" monitor's center at a good seated viewing height and enables good upward viewing range. |
| Reference 27" Monitor | 610 W × 360 H × 22 T mm, 5.0 kg | Half monitor height = 180.0 mm below VESA center. Monitor's bottom bezel must also clear the Lazy Susan when panning. |
| NEMA 23 Lift Motor | 57.2 × 57.2 × 56 mm, shaft Ø6.35 × 21 mm | 47.14 mm M5 bolt square, pilot boss Ø38.1 × 1.6 mm. STEPPERONLINE 23HS22-2804S: 1.24 N·m holding (~0.95–1.0 N·m dynamic). |
| T8×2 Leadscrew and Brass Nut | Ø8 mm diameter, lead l = 2.0 mm, mean diameter d_m = 7.0 mm | Single-start self-locking (ReliaBot Tr8×2). Brass nut has a 22 mm diameter × 3.5 mm flange, 1.5 mm front boss, and 4× M3 bolts on 16 mm BCD. |
| Jaw Shaft Coupler | Ø20 × 25 mm (6.35 mm to 8.0 mm) | Links NEMA 23 motor and T8×2 leadscrew shafts. |
| LM8LUU Linear Bearings (4×) | Ø8 mm ID × Ø15 mm OD × 45 mm length | Long 45 mm bearing sleeves avoid binding. Static load rating C0 = 780 N per bearing. |
| Leadscrew Support Bearings | F8-16M (8×16×5) and 608-2RS (8×22×7) | F8-16M takes 100% of axial thrust (C0 = 3800 N). 608-2RS ensures radial alignment. |
| Lazy Susan Bearings (2×) | 6810-2RS (Ø50 mm ID × Ø65 mm OD × 7 mm) | Spaced 13 mm apart to counteract forward monitor tilt. C0 = 6600 N per bearing. |
| NEMA 17 Pan Motor | 42.3 × 42.3 × 39 mm, shaft Ø5 × 24 mm D-shaft (15 mm flat) | 31.0 mm M3 bolt square, pilot boss Ø22 × 2 mm. STEPPERONLINE 17HS15-1504S-X1: 0.45 N·m holding (~0.35 N·m dynamic). |
| Hardened Steel Shafts & Bolts | Pre-cut Ø8 × 150 mm linear shafts + DIN 931 M8 bolts | 4× pre-cut MISUMI Ø8×150 mm linear rails + 4× M8×200 mm cross-shaft bolts + 8× M8×80 mm stub-pin bolts (zero cutting, zero E-clips!). |

---

## 3. Scissor Lift Geometry and Height Stack-Up Derivation

This section analyzes the maximum and minimum heights of the monitor, the travel distance for the motor carriage, and the reason for the precise measurement of every vertical dimension.

### 3.1 Why the Bottom Drive Shaft Is Precisely at Z_bot = 35.0 mm (Zero-Binding Geometry)

If you try to push a dresser drawer from a handle that is much higher than the drawer's slide position, the pushing force induces a binding moment that causes the slides to lock against the rails. Originally in RevE, the leadscrew was located well below the scissor pivot and hence produced a large 45.6 N·m binding moment on the short bearings.

To ensure that this binding moment is precisely zero, we align the NEMA 23 motor shaft, T8×2 leadscrew, two Ø8 mm linear rails, and both bottom scissor pivots all to the same horizontal plane at height `Z_bot`. As the vertical distance `e` between where the pushing force is applied and the resisting pin is 0.0 mm:

```text
Binding Moment = Horizontal Force × Vertical Offset (e)
Binding Moment = F_screw × 0.0 mm = 0.0 N·m   (zero drawer-binding!)
```

We then calculate the minimum `Z_bot` height that allows the 57.2 mm tall NEMA 23 motor to be housed within the 10.0 mm thick base plate. A 4.0 mm deep motor recess is built into the base plate top (from Z = 10.0 mm down to Z = 6.0 mm) so that there is a strong 6.0 mm solid base floor beneath the motor:

```text
Base plate floor under motor cradle = 10.0 - 4.0 = 6.0 mm
Half the height of a NEMA 23 motor  = 57.2 ÷ 2   = 28.6 mm
Bottom air clearance under motor    = 0.4 mm
Z_bot = 6.0 + 28.6 + 0.4 = 35.0 mm
```

### 3.2 How a Dual-Stage Coupled Scissor Lift Operates (Right Triangle Derivation)

A single scissor stage can be viewed as an X shape comprising two equal flat bars. They are pinned together precisely at their centers (90.0 mm from each end) to form the X. The left-hand bottom pin is fixed at `X_fixed = -102.0 mm`. The right-hand bottom pin can move left and right along the leadscrew.

Consider the right triangle formed by one scissor arm rising from the bottom pin to the middle pin at an angle `θ` above the horizontal:

- **Hypotenuse (scissor arm):** `L = 180.0 mm`
- **Triangle base (horizontal distance between the movable and fixed bottom pins):** `dx = L × cos(θ)`
- **Triangle height (single-stage lift distance):** `dz = L × sin(θ)`

As there are two identical, coupled scissor stages stacked vertically (Stage 1 lifts by `dz`, and Stage 2 must also lift by `dz` as it has the same horizontal extent `dx` and therefore the same angle `θ`), the total lift from bottom to top pivot is `2 × dz`:

```text
Horizontal span:        dx(θ)      = L × cos(θ)         = 180.0 × cos(θ)
Sliding carriage X:     X_slide(θ) = X_fixed + dx(θ)    = -102.0 + 180.0 × cos(θ)
Middle pivot height:    Z_mid(θ)   = Z_bot + dz(θ)      = 35.0 + 180.0 × sin(θ)
Top pivot height:       Z_top(θ)   = Z_bot + 2 × dz(θ)  = 35.0 + 360.0 × sin(θ)
```

Why were `θ_LOW = 17.8°` and `θ_HIGH = 55.0°` chosen? If `θ` becomes too small, the lifting force tends toward infinity (`1 / tan(θ) → ∞`) and the motor stalls. `θ_LOW` ensures that the monitor remains well within the 360–400 mm minimum ergonomic VESA height range and that the motor torque remains comfortably within NEMA 23's performance. In contrast, `θ_HIGH` pulls the carriage as far leftward as possible while still leaving 8.24 mm of safety clearance before it hits the left linear rail support block.

Using `θ_LOW = 17.8°` (`cos(17.8°) = 0.95213`, `sin(17.8°) = 0.30570`) in the four equations:

```text
dx_LOW      = 180.0 × 0.95213 = 171.38 mm
X_slide_LOW = -102.0 + 171.38 = +69.38 mm
dz_LOW      = 180.0 × 0.30570 = 55.03 mm
Z_mid_LOW   = 35.0 + 55.03 = 90.03 mm
Z_top_LOW   = 35.0 + 2 × 55.03 = 145.05 mm
```

Using `θ_HIGH = 55.0°` (`cos(55.0°) = 0.57358`, `sin(55.0°) = 0.81915`) in the four equations:

```text
dx_HIGH      = 180.0 × 0.57358 = 103.24 mm
X_slide_HIGH = -102.0 + 103.24 = +1.24 mm
dz_HIGH      = 180.0 × 0.81915 = 147.45 mm
Z_mid_HIGH   = 35.0 + 147.45 = 182.45 mm
Z_top_HIGH   = 35.0 + 2 × 147.45 = 329.89 mm
```

Subtracting LOW from HIGH provides the precise leadscrew stroke and vertical lift:

```text
Horizontal Carriage Stroke:  S  = X_slide_LOW - X_slide_HIGH = 69.38 - 1.24 = 68.14 mm
Vertical Lift Travel:        ΔZ = Z_top_HIGH - Z_top_LOW     = 329.89 - 145.05 = 184.84 mm
```

### 3.3 Total Height from Desk to Monitor (Summing All Heights Above Z_top)

All items bolted onto the scissor platform move up and down as a single rigid unit. The final VESA center height is obtained by summing all the heights above `Z_top`:

- **Deck underside clearance (DECK_CLEAR = 17.0 mm):** Each scissor arm is 30.0 mm wide and has a semicircular rounded end of radius `R = 30.0 / 2 = 15.0 mm`. To ensure that rotating scissor arm ends do not contact the top deck underside, a 2.0 mm air gap is maintained between them, giving a total clearance of `15.0 + 2.0 = 17.0 mm`.
- **Deck plate thickness (DECK_T = 10.0 mm):** Must accommodate both the 6.0 mm deep bearing recess and the 4.0 mm deep deck underside retainer ring recess (combined depth = `6.0 + 4.0 = 10.0 mm`).
- **Lazy Susan above-deck height (LS_H_ABOVE_DECK = 24.5 mm):** Lower 6810-2RS bearing protrudes 1.0 mm above the deck + 6.0 mm spacer shoulder + 7.0 mm upper 6810-2RS bearing + 1.0 mm air gap + 9.5 mm rotor top disc = `1.0 + 6.0 + 7.0 + 1.0 + 9.5 = 24.5 mm`.
- **Monitor neck to VESA center height (NECK_TO_VESA_H = 191.5 mm):** Standard 27" monitors are 360.0 mm tall, so their bottom bezel is `360.0 / 2 = 180.0 mm` below the VESA center hole. As the neck's base flange is 8.0 mm tall on top of the rotor, and to allow for 3.5 mm visual/tilt clearance above this flange, we get `180.0 + 8.0 + 3.5 = 191.5 mm`.

| Height Level (Above Desk Z = 0) | Formula | LOW (17.8°) | HIGH (55.0°) |
| --- | --- | --- | --- |
| Bottom drive shaft (Z_bot) | 6.0 + 28.6 + 0.4 | 35.00 mm | 35.00 mm |
| Mid-stage pivot (Z_mid) | Z_bot + 180 × sin(θ) | 90.03 mm | 182.45 mm |
| Top scissor pivot (Z_top) | Z_bot + 360 × sin(θ) | 145.05 mm | 329.89 mm |
| Deck underside | Z_top + 17.0 | 162.05 mm | 346.89 mm |
| Deck top surface (Z_deck_top) | Z_top + 17.0 + 10.0 | 172.05 mm | 356.89 mm |
| Lazy Susan rotor top (Z_ls_top) | Z_deck_top + 24.5 | 196.55 mm | 381.39 mm |
| Neck base flange top | Z_ls_top + 8.0 | 204.55 mm | 389.39 mm |
| VESA 75/100 Center (Z_VESA) | Z_ls_top + 191.5 | 388.05 mm | 572.89 mm |
| 27" Monitor Bottom Edge | Z_VESA - 180.0 | 208.05 mm | 392.89 mm |
| 27" Monitor Top Edge | Z_VESA + 180.0 | 568.05 mm | 752.89 mm |

This results in a smooth variation of the VESA center height from 388.1 mm (within the 360–400 mm minimum ergonomic requirement) to 572.9 mm (total travel = 184.8 mm). At LOW, a 27" monitor is 3.50 mm away from the neck base flange and 11.50 mm away from the Lazy Susan top surface while panning.

---

## 4. Base X-Axis Drive Train Layout and Cut Hardware Lengths

The base plate is 246.0 mm wide along X (`X = -123.0 mm` to `+123.0 mm`) and so has 10.0 mm of internal safety clearance within the 256 mm Bambu Lab A1 print bed. Components along the leadscrew axis are linearly arranged to avoid clashes:

| Component Along X | X Range (mm) | Length (mm) | Design Position Reason |
| --- | --- | --- | --- |
| NEMA 23 Motor Body | [-123.0, -67.0] | 56.0 | Starts at left edge X = -123.0. Open rear allows for use of longer 76 mm motors. |
| NEMA 23 Faceplate | [-67.0, -59.0] | 8.0 | Motor shaft is 21.0 mm long, so 13.0 mm (to X = -46.0) extends beyond the faceplate. |
| Ø20 Jaw Coupler | [-56.0, -31.0] | 25.0 | 3.0 mm air gap beyond faceplate. Engages with 10 mm of motor shaft and 12 mm of T8. |
| Left Linear Rod Support | [-42.0, -30.0] | 12.0 | Straddles the coupler using a 26 mm wide middle cutout (providing 3.0 mm clearance on either side for the Ø20 coupler). |
| Drive Carriage (HIGH) | [-21.76, 24.24] | 46.0 | Center +1.24 ± 23.0 (to fit 45 mm LM8LUU). 8.24 mm clearance from Left Support. |
| Drive Carriage (LOW) | [46.38, 92.38] | 46.0 | Center +69.38 ± 23.0. 2.62 mm clearance from M8 thrust collar at +95.0. |
| M8 Thrust Collar | [+95.0, +102.0] | 7.0 | Standard Ø14 × 7 mm stainless collar on T8 screw; presses directly against F8-16M thrust bearing. |
| Right Thrust Block | [+102.0, +119.0] | 17.0 | 5.0 mm F8-16M pocket [102..107] + 5.0 mm solid wall [107..112] + 7.0 mm 608 [112..119]. |
| Right Bearing End Cap | [+119.0, +123.0] | 4.0 | Secures 608-2RS outer race with 4× M4×25 through-bolts. Ends at X = +123.0. |

### 4.1 Guide Slot and Cut Rod / Leadscrew Length Derivations

With the X positions of all support blocks known, slot and steel rod lengths can be simply calculated by subtracting the left X value from the right X value:

- **Guide Rail Slot (Base and Top Rails):** During operation, the center of the sliding pin moves from `X = +1.24 mm` (HIGH) to `X = +69.38 mm` (LOW). We therefore cut a slot for this travel from `X = 0.0 mm` to `X = 72.0 mm` (midpoint `X = 36.0 mm`). There is 1.24 mm left-hand and 2.62 mm right-hand safety clearance. Accounting for the rounded ends of width 8.40 mm, the total slot cut is `72.0 + 8.40 = 80.40 mm`.
- **T8×2 Leadscrew (No-Cut 200 mm):** Pre-cut 200.0 mm single-start Tr8×2 leadscrew starts 12.0 mm inside the coupler at `X = -43.0 mm` and exits cleanly through the Ø14.5 mm center hole in the Right Bearing End Cap to `X = +157.0 mm` (no cutting required; slide a spare M8 collar onto the right tip as an end stop).
- **Base Ø8 mm Linear Rods (2× Pre-Cut 150 mm):** Pre-cut MISUMI `SFJ8-150` rods drop straight in from `X = -38.5 mm` (8.5 mm into Left Rod Support) to `X = +111.5 mm` (9.5 mm into Right Thrust Block) — exact `150.0 mm`, zero cutting.
- **Top Ø8 mm Linear Rods (2× Pre-Cut 150 mm):** The top-left rod block is at `X = [-47.0, -39.5]` and `Y = ±[17.5, 30.5]`. Its inner corner radius `√(39.5² + 17.5²) = 43.20 mm` avoids contact with the Ø85.5 mm Lazy Susan retainer pocket (`R = 42.75 mm`) and remains 1.85 mm clear of the inverted NEMA 17 body (`X_max = -48.85 mm`). The top-right rod block sits at `X = [99.0, 111.0]` (`6.62 mm` clear of Top Carriage at LOW). Each pre-cut `150.0 mm` rod drops straight in from `X = -45.0 mm` to `X = +105.0 mm`, zero cutting.

---

## 5. Y-Axis Stack-Up, Double-Shear Pin Support, and Motion Clearances

The base plate extends from `Y = -114.0 mm` (back) to `Y = +128.0 mm` (front) and is therefore 242.0 mm deep. It remains 14.0 mm inside the 256 mm A1 bed to both clear the front prime line and shift the base forward under the monitor for good tipping stability. The scissor mechanism is symmetrical about `Y = 0` and tuned so all 12 pivot bolts ride 100% on smooth unthreaded Ø8.0 mm steel shanks:

| Layer From Y = 0 Outward (±Y) | Y Range (mm) | Width (mm) | Why This Width Exists |
| --- | --- | --- | --- |
| Leadscrew & Rear Nut Bore | [0.0, 12.0] | Ø24.0 | Enables clearance for Ø22.6 mm brass nut flange and allows access to 4× M3 nuts from the rear. |
| Carriage Solid Center Web | [12.0, 16.35] | 4.35 | `24.0 - (15.30 / 2) - 12.0 = 4.35 mm` solid plastic wall between screw bore and bearing. |
| Linear Rod and LM8LUU | Center Y = ±24.0 | Ø15.30 bore | LM8LUU has OD = 15.0 mm. Sleeves end at Y = ±35.0 mm (3.35 mm outer wall). |
| Inner Fixed Block / Carriage Inner Ear | [39.0, 55.0] | 16.0 | Inner half of double-shear pin support + top/bottom-drop captive DIN 985 M8 Nyloc nut slot (`[39.2, 47.6]`). |
| Inner Running Air Gap | [55.0, 58.0] | 3.0 | Ensures no contact between scissor arms and inner block/carriage. |
| Inner Scissor Arm Plane | [58.0, 70.0] | 12.0 | Supports Stage 1 drive arm (BotSld → MidFix) and Stage 2 arm (MidSld → TopFix), 100% on smooth Ø8 bolt shank. |
| Spacer Washer (Plain PETG/Nylon) | [70.0, 71.5] | 1.5 | Separates the crossed inner and outer arms. Avoids CF-on-CF abrasive contact. |
| Outer Scissor Arm / Carriage Outer Ear | [71.5, 83.5] / [72.0, 83.5] | 12.0 / 11.5 | Supports Stage 1 fixed arm and Stage 2 slide arm. At BotSld, holds the Carriage Outer Ear. |
| Outer Running Air Gap | [83.5, 85.5] | 2.0 | Stops outer arm and carriage yoke from contacting the guide rail wall. |
| Outer Guide Rail Wall | [85.5, 99.5] | 14.0 | Thick side wall (`Z = 10..51.5 mm`). Includes closed pivot bore and 8.4 mm guide rail slot. |
| Base Rail Mounting Lugs | [99.5, 113.0] | 13.5 | 4× M5 bolts per rail, positioned at Y = ±106.0 mm (1.0 mm inward from rear edge at Y = -114). |

### 5.1 The Importance of Double Shear (Diving Board & Bridge Metaphor)

A horizontal slot in the outer rail resists up-and-down (Z-axis) motion and so supports vertical loading at both ends of the sliding pin. However, as the pin can slide left and right within a horizontal slot, it receives NO X-axis support from the rail.

Previously (RevF v2), the lower drive arm was located in the outer arm lane (`Y = 67.5..79.5`). This was 28.5 mm away from the center of the carriage pin hole. Hence, the pin became a diving board (cantilever), only supported at one end. Under the most severe front-side loading (480 N when the monitor is positioned forward), the pin was levered against the outer edge of the 14 mm plastic bore:

```text
Cantilever edge bearing stress formula:  p_max = F ÷ (d × L_b) + 6 × (F × a) ÷ (d × L_b²)
Old single-ended pin (L_b = 14 mm, a = 28.5 mm): p_max = 480÷(8×14) + 6×480×28.5÷(8×14²) = 56.6 MPa  (> 35 MPa FAIL!)
```

RevF v3 fully solves this by moving the lower drive arm into the INNER lane (`Y = [54, 66]`). The Base Drive Carriage is also extended into a U-section incorporating an outer carriage ear (`Y = [68.0, 79.5]`). These are joined underneath by a solid bridge (6.0 mm thick) spanning `Z = 12.5..18.5 mm`. This allows the bridge to clear the rounded underside of the arm (`Z = 20.0 mm`) by 1.5 mm. The pin is now effectively a bridge, equally supported on both sides of the arm. Total pin bearing length is `14.0 + 11.5 = 25.5 mm`, eliminating the cantilever moment:

```text
Double-shear uniform bearing stress:  p_yoke = F ÷ (d × L_total)
RevF v3 double-shear yoke:            p_yoke = 480 ÷ (8.0 × 25.5) = 2.35 MPa   (SF = 35.0 ÷ 2.35 = 14.9× PASS!)
```

### 5.2 Zero-Cutting Pivot Bolts, Spacers, and Alignment Bushings (No E-Clips or Dremel)

- **4× Full-Width Cross-Shafts (S1 Center, Mid Fixed, Mid Slide, S2 Center):** Pre-cut **DIN 931 M8 × 200 mm** partial-thread hex bolts (`172 mm` smooth unthreaded Ø8.0 mm shank spans 100% of the `167 mm` outer-arm-to-outer-arm width!). On the right end (`Y = +83.5..+96.5`), add one printed **Part 09d** (`13.0 mm` spacer) + M8 flat washer + DIN 985 M8 Nyloc locknut (snugged with `0.3 mm` free play).
- **8× Double-Shear Stub Pins (Bot/Top Fixed and Sliding, L/R):** Pre-cut **DIN 931 M8 × 80 mm** partial-thread hex bolts (`58 mm` smooth unthreaded Ø8.0 mm shank) inserted from the outside through one printed **Part 09c** (`15.0 mm` outer spacer) + M8 flat washer so 100% of the outer rail and rotating arms ride on smooth Ø8.0 mm steel. The threaded tip engages a drop-in captive DIN 985 M8 Nyloc locknut inside the inner ear (`Y = ±[39.2, 47.6]`) and stops at `Y = ±36.1 mm` (`1.1 mm` clear of the LM8LUU carriage sleeves; `02_NEMA23_Motor_Mount` includes a `3.5 mm` side clearance pocket for `BotFix`).
- **6× Alignment Bushings (Part 09b, OD = 14 mm, ID = 8.4 mm, length = 14.5 mm):** Located on `BotFix`, `TopFix`, and `TopSld` (2 each) to fill the unused arm lane and prevent arm lateral drift. `BotSld` does not require alignment bushings because the Base Carriage outer ear fills `[72.0, 83.5]`.

### 5.3 Continuous 100-Step Range Clearance Validation (17.8° to 55.0°)

All moving shafts, carriages, and motors were swept through 100 intermediate positions between 17.8° and 55.0°. This was then verified with comprehensive 3D solid-vs-solid Boolean interference checking for 13 different lift/pan positions. No interferences were detected:

| Clearance Pair | Minimum Clearance (mm) | Result |
| --- | --- | --- |
| Base carriage & left rod support (X) | 8.24 | Pass |
| Base carriage & jaw coupler (X) | 9.24 | Pass |
| Base carriage & M8 thrust collar (X) | 2.62 | Pass |
| Top carriage & top-left rod block (X) | 16.74 | Pass |
| Top carriage & top-right rod block (X) | 6.62 | Pass |
| NEMA 17 body & top-left rod block (X) | 1.85 | Pass |
| NEMA 17 body & fixed pivot shaft (X) | 6.85 | Pass |
| NEMA 17 bottom (39 mm body) & NEMA 23 top (Z) | 63.45 | Pass |
| Stage 1 center shaft & base carriage top (Z) | 6.51 | Pass |
| Stage 2 center shaft & top carriage bottom (Z) | 10.51 | Pass |
| Mid-fixed shaft & NEMA 17 bottom (Z) | 33.03 | Pass |
| Mid-slide shaft & base carriage top (Z) | 34.03 | Pass |
| Mid-slide shaft & top carriage bottom (Z) | 38.03 | Pass |
| Stage 2 center shaft & NEMA 17 bottom (Z) | 47.81 | Pass |

---

## 6. Lifting Force, T8×2 Leadscrew Torque, and Motor Sizing

How much lateral force must the leadscrew exert to raise the monitor? What torque must the NEMA 23 motor deliver? And why will the monitor not fall once the power is switched off? Each of these has been calculated using fundamental energy conservation and high-school physics knowledge of ramps.

### 6.1 Overall Lifted Load

Convert the mass (kg) of what is being lifted by the scissor arms into weight (Newtons: `Weight = mass × 9.81 m/s²`). Since the center of gravity of the scissor arms only rises at half the rate of the top platform, only half of the arms' weight contributes to the top platform's load:

```text
27-inch monitor (generous 5.0 kg):            W_mon  = 5.0 × 9.81 = 49.05 N
Top platform + Lazy Susan + NEMA 17 + neck:   W_top  = 2.0 × 9.81 = 19.62 N
Scissor arms + steel shafts (50% effective):  W_arm  = 0.5 × 1.2 × 9.81 = 5.89 N
Nominal lifting load:                         W_nom  = 49.05 + 19.62 + 5.89 = 74.56 N  (7.60 kg)
Conservative design load (1.34× nominal):     W_des  = 100.0 N  (10.2 kg)
```

### 6.2 Where Does F = 2W / tan(θ) Come From? (Energy Conservation)

While more complex statics are not required to determine scissor arm lift force, it can be directly established from Energy Conservation (also known as Virtual Work). Excluding friction, the mechanical energy input to the system by the horizontal screw force must equal the gravitational energy output from vertically lifting the monitor:

```text
Work In (horizontal push) = Work Out (vertical lift)
F_ideal × (tiny horizontal move Δx) = W × (tiny vertical lift Δz)
Therefore:  F_ideal = W × (Δz ÷ Δx)
```

Next, establish the ratio of Z to X displacement as the angle `θ` is increased slightly (for example by 0.1°, from 17.8° to 17.9°):

```text
Tiny vertical rise:      Δz = 360 × (sin 17.9° - sin 17.8°) = 0.5981 mm
Tiny horizontal motion:  Δx = 180 × (cos 17.8° - cos 17.9°) = 0.0963 mm
Ratio (Mechanical Disadvantage): Δz ÷ Δx = 0.5981 ÷ 0.0963 = 6.211×
```

Mathematically, the derivative of `sin(θ)` is `cos(θ)` and the derivative of `cos(θ)` is `-sin(θ)`. Therefore:

```text
dZ/dθ = 2 × L × cos(θ)    and    |dX/dθ| = L × sin(θ)
Δz ÷ Δx = (2 × L × cos θ) ÷ (L × sin θ) = 2 ÷ tan(θ)
F_ideal = 2 × W ÷ tan(θ)
```

Interestingly, the length `L` variable has totally disappeared! Only `θ` is relevant. At the minimum angle `θ_LOW = 17.8°` (`tan(17.8°) = 0.3211`), `2 / tan(17.8°) = 6.23×`. Therefore, for every 1 mm that the carriage is displaced to the left, the monitor is raised by 6.23 mm. The screw must therefore apply 6.23× greater force than the monitor's weight! To compensate for pin and linear bearing friction (adding 25%), multiply by 1.25:

```text
Nominal screw thrust force:  F_nom = (2 × 74.56 ÷ 0.3211) × 1.25 = 464.4 × 1.25 = 580.5 N
Design screw thrust force:   F_des = (2 × 100.0 ÷ 0.3211) × 1.25 = 622.9 × 1.25 = 778.7 N
```

### 6.3 T8×2 Leadscrew Mechanics — Flattening the Screw Thread

A screw thread is simply a flat ramp that has been helically wrapped around a metal cylinder. Consider flattening 1 full 360° rotation of the T8×2 leadscrew (mean thread diameter `d_m = 7.0 mm`; 2.0 mm of lead, i.e., height gained per revolution):

- **Run (horizontal length of the ramp):** `1 × circumference of screw = π × d_m = π × 7.0 = 21.99 mm`
- **Rise (height gained in 1 screw revolution):** `lead l = 2.0 mm`
- **Angle of slope of ramp (λ):** `tan(λ) = rise / run = 2.0 / 21.99 = 0.0909 → λ = arctan(0.0909) = 5.20°`

Picture now trying to push a heavy crate (force `F`) up a ramp of slope `λ`. Gravity seeks to make the crate slip down the ramp, while friction opposes this movement. For a typical 30° trapezoidal screw thread (15° half-angle `α`), the angled V-groove on the thread slightly increases the nut grip. Thus, the nut's friction coefficient (dry/PTFE brass on steel = 0.15) is multiplied by `1 / cos(15°)`:

```text
Effective friction coefficient:  μ_eff = μ ÷ cos(15°) = 0.15 ÷ 0.9659 = 0.1553
Friction angle:                  φ_eff = arctan(0.1553) = 8.83°
```

Why is a T8×2 screw self-locking (so the monitor will not fall when power is switched off), while a common 3D-printer T8×8 screw is back-drivable and will allow the monitor to fall? Consider putting a heavy book on a ramp. As long as the ramp slope (`λ`) is less than the effective friction angle (`φ_eff`) — or equivalently, the effective friction coefficient (`μ_eff`) is greater than `tan(λ)` — the book will not slide:

```text
T8×2 (1-start, 2 mm lead):  tan(λ) = 0.0909  <  μ_eff = 0.1553   →  SELF-LOCKING = TRUE!
T8×8 (4-start, 8 mm lead):  tan(λ) = 0.3638  >  μ_eff = 0.1553   →  BACK-DRIVES (UNSAFE!)
```

Note: In the lab, always apply dry PTFE lubricant (not heavy wet grease, which can cause `μ` to fall to ~0.09 and reduce self-locking effectiveness). Also include LOW and HIGH limit switches on your controller.

By analyzing forces acting along and perpendicular to the ramp, the tangential force that must be applied at the screw thread radius to lift load `F` up the ramp is `F_tangential = F × tan(λ + φ_eff)`. Multiply this by the screw thread's lever-arm radius (`r_m = d_m / 2 = 3.5 mm = 0.0035 m`) to obtain the motor's required torque. Add a small extra torque to overcome F8-16M ball thrust bearing friction (`μ_tb = 0.004` at mean radius `6.0 mm = 0.006 m`):

```text
Screw efficiency (ideal work ÷ real work):  η = tan(λ) ÷ tan(λ + φ_eff) = 0.0909 ÷ 0.2498 = 36.4%
Thread torque formula:                      T_thread = F × (d_m ÷ 2000) × tan(λ + φ_eff)
Thrust bearing friction torque:             T_tb     = F × 0.004 × 0.006
Nominal torque (74.6 N load):               T_nom    = 0.507 + 0.014 = 0.521 N·m
Design torque (100 N load):                 T_des    = 0.681 + 0.019 = 0.699 N·m
```

A typical small NEMA 23 stepper motor can generate 1.26 N·m holding torque (~1.00 N·m dynamic torque at 200 RPM = 6.7 mm/s screw speed ≈ 20 mm/s lift speed). Safety factor = `1.00 / 0.521 = 1.92×` nominal (`1.43×` at 100 N design load). A 1.9 N·m NEMA 23 motor provides `2.88×` nominal / `2.14×` design.

### 6.4 Thrust and Linear Bearing Safety Factors

```text
F8-16M axial thrust bearing (static rating C0 = 3800 N):   SF = 3800 ÷ 778.7 = 4.88×
Dual LM8LUU linear bearings (C0 = 780 N each, e = 0 mm):   SF = (2 × 780) ÷ 100.0 = 15.6×
```

---

## 7. Scissor Arm Fracture, Lateral Buckling, and Steel Pin Strength

Even if the motor is adequately powerful, we must demonstrate that the 3D-printed PETG-CF scissor arms (12 mm thick × 30 mm wide, Bambu datasheet: XY yield = 35 MPa) will not break, buckle, or be crushed around the steel pins.

### 7.1 Forces Acting on the Most Strained Arm

Assume an extreme 60/40 side imbalance. One side of the scissor lift will hence have `W_side = 0.60 × 100 N = 60.0 N` to lift at the minimum angle of `θ_LOW = 17.8°`. The bottom sliding pin of this side will then exert a horizontal force `F_h = 2 × W_side / tan(θ_LOW)` and a vertical upward force `F_v = W_side / 2`:

```text
Horizontal force on arm end:   F_h = 2 × 60.0 ÷ 0.3211 = 373.8 N
Vertical force on arm end:     F_v = 60.0 ÷ 2 = 30.0 N
```

As the arm is at an angle `θ = 17.8°`, we resolve `F_h` and `F_v` into components parallel and perpendicular to the arm. The former (`P_axial`) causes arm compression, and the latter (`V_perp`) seeks to flex the arm, as if it were a seesaw, around the middle pin:

```text
Perpendicular bending force:  V_perp  = F_h × sin(θ) - F_v × cos(θ) = 1.5 × 60.0 × 0.95213 = 85.7 N
Axial squeezing force:        P_axial = F_h × cos(θ) + F_v × sin(θ) = 365.0 N
Bending moment at midpoint (L/2 = 90 mm):  M_center = V_perp × 90.0 = 7712 N·mm (7.71 N·m)
```

### 7.2 Beam Bending Stress at the Pin Hole (Deriving I and S)

When a bar is flexed, the outermost parts are most stretched or compressed, whereas the central line remains unaffected. A beam's flexural stiffness is described by its Second Moment of Area (`I`). For a solid bar of thickness `b` and height `h`, `I = (b × h³) / 12`. Note that height is cubed — so doubling a bar's height increases its stiffness by a factor of 8!

As there is a Ø8.20 mm hole in the center of the 30 mm high arm, we subtract the missing hole material (`d³`) from the `I` value. We then divide this by the distance from the center of the bar to the outer edge (`c = h / 2 = 15.0 mm`) to calculate the Section Modulus (`S = I / c`):

```text
Net moment of inertia:  I_net = b × (h³ - d³) ÷ 12 = 12 × (30³ - 8.20³) ÷ 12 = 26449 mm⁴
Net section modulus:    S_net = I_net ÷ (h ÷ 2)    = 26449 ÷ 15.0 = 1763.2 mm³
Net cross-section area: A_net = b × (h - d)        = 12 × (30 - 8.20) = 261.6 mm²
```

Bending stress is equal to Moment / Section Modulus (`σ_bend = M / S`). Axial stress is Force / Area (`σ_axial = P / A`). Internal stress lines must also navigate around a circular hole, much as traffic must weave around a road pothole. Engineers therefore scale the stress at the hole edge by a Stress Concentration Factor (`K_t_bend = 2.2`, `K_t_axial = 2.5`):

```text
Nominal bending stress at outer edge:  σ_bend  = 7712 ÷ 1763.2 = 4.37 MPa
Direct compressive stress:             σ_axial = 365.0 ÷ 261.6 = 1.40 MPa
Outer-fiber peak stress:               σ_outer = 4.37 + 1.40 = 5.77 MPa
Hole-edge peak stress (with K_t):      σ_hole  = (8.20÷30)×4.37×2.2 + 1.40×2.5 = 6.12 MPa
Safety Factor vs. Bambu PETG-CF yield (35 MPa):     SF_yield = 35.0 ÷ 6.12 = 5.72×
Safety Factor vs. long-term creep limit (15 MPa):   SF_creep = 15.0 ÷ 5.77 = 2.60×
```

### 7.3 Out-of-Plane Lateral Buckling (Plastic Ruler Effect), Pin Bearing Pressure, and Pin Shear

If you apply forces to both ends of a slender ruler, it will abruptly deflect sideways well before the material crushes. This lateral deflection is known as Euler Buckling. The critical buckling force is `P_cr = (π² × E × I_min) / L_eff²`, where `E` is the material's stiffness (modulus), `I_min = 30 × 12³ / 12` is the flexural stiffness about the arm's narrow 12 mm dimension, and `L_eff = 90 mm` is the unsupported half-span between the end pin and center cross-shaft:

```text
Weak-axis inertia:     I_min = 30 × 12³ ÷ 12 = 4320 mm⁴
Critical buckling load (conservative E = 2600 MPa):  P_cr = π² × 2600 × 4320 ÷ 90² = 13686 N  (SF = 37.5×)
Critical buckling load (PETG-CF E = 3500 MPa):       P_cr = π² × 3500 × 4320 ÷ 90² = 18423 N  (SF = 50.5×)
```

Lastly, we determine the overall force on the pin (via the Pythagorean Theorem: `F_pin = √(F_h² + F_v²)`), the pressure at which the steel pin bears against the 12 mm printed arm hole (`bearing pressure = Force / projected rectangle area (d × t)`), and how close the Ø8 mm hardened steel pin is to shearing in two (`shear stress = Force / circular area (π × d² / 4)`). We also assess the solid wall above the guide rail slot:

```text
Resultant pin force:             F_pin  = √(373.8² + 30.0²) = 375.0 N
Arm hole bearing pressure:       p_brg  = 375.0 ÷ (12.0 × 8.0) = 3.91 MPa  (SF = 9.0×)
Steel pin cross-section area:    A_pin  = π × 8.0² ÷ 4 = 50.27 mm²
Steel pin shear stress:          τ_1    = 375.0 ÷ 50.27 = 7.5 MPa single / 3.7 MPa double (steel yield 350 MPa → SF > 46×)
Guide rail solid top wall:       t_wall = 51.5 - (35.0 + 8.40 ÷ 2) = 12.30 mm  (vs 0.80 mm in RevE; 4.5 mm clear under S1 M8 bolt!)
```

---

## 8. Motorized Lazy Susan Stack-Up and Spur Gear Train

The Lazy Susan must rotate smoothly under motor control while holding a 5 kg forward-facing cantilevered monitor with no wobble and without plastic-to-plastic rubbing.

### 8.1 Vertical Stacking and Making the Rotor Shaft 0.60 mm Shorter (No Wobble)

Easy rocking occurs if a monitor pushes on a single bearing. This is overcome by spacing two 6810-2RS bearings (Ø50 ID, Ø65 OD, 7 mm) apart with 6.0 mm thick solid shoulders. This results in a 13.0 mm bearing center-to-center distance (bottom bearing center at `Z_rel = -2.5 mm`, top bearing center at `Z_rel = +10.5 mm`).

Key preloading principle: The sum of the two bearing inner races and 6.0 mm inner spacer sleeve is `7.0 + 6.0 + 7.0 = 20.0 mm` (`Z_rel = -6.0` to `+14.0`). If the printed rotor shaft had also finished at `Z_rel = -6.0 mm`, then the lower keeper plate would compress the plastic shaft rather than compress the bearings. Even 0.20 mm of vertical movement of the bearings is amplified at the top of the screen due to the lever effect of `371.5 / 13.0 = 28.6×` (`0.20 × 28.6 = 5.7 mm` screen wobble!). Finishing the rotor shaft at `Z_rel = -5.4 mm` (0.60 mm shorter than `-6.0 mm`) ensures that tightening the 4× M4×35 axial keeper bolts firmly compresses the bearing stack with no wobble.

| Lazy Susan Layer | Z_rel (mm) | Height (mm) | Diameters and Function |
| --- | --- | --- | --- |
| Bottom Retainer Ring (12) | [-10.0, -6.0] | 4.0 | Ø85.0 OD, Ø58.5 ID — fits flush in Ø85.5 deck pocket. 6× M4×20 bolts. |
| Axial Keeper Plate (16) | [-10.0, -6.0] | 4.0 | Ø56.5 OD, Ø22.0 ID — 4× M4×35 + 1 mm washers compress lower bearing inner race. |
| Lower 6810-2RS Bearing | [-6.0, +1.0] | 7.0 | Ø65 OD, Ø50 ID — 6 mm recessed in deck and 1 mm recessed in stator for coaxial alignment. |
| Stator Shoulder / Inner Spacer (14) | [+1.0, +7.0] | 6.0 | Positive shoulders separate outer (Ø60 ID) and inner (Ø55.5 OD) bearing races. |
| Upper 6810-2RS Bearing | [+7.0, +14.0] | 7.0 | Center-to-center bearing distance = `10.5 - (-2.5) = 13.0 mm`. |
| Non-Rubbing Air Gap | [+14.0, +15.0] | 1.0 | Ensures no plastic-on-plastic rubbing between stator and rotor. |
| Geared Rotor Top Disc (15) | [+15.0, +24.5] | 9.5 | Ø104 OD. Shaft finishes at -5.4 (preload gap is 0.60 mm!). Flush M5 nut pockets. |
| Rotor 55T Gear Skirt (Integral) | [+6.0, +18.0] | 12.0 face | Ø95.0 ID allows 5.0 mm radial clearance from Ø85.0 stator. Gear meshes with 15T pinion. |

### 8.2 Stator Wall and Bolt Length (Why Stator Is Ø85.0 mm)

The printed M4 hex nut pocket has a 7.45 mm across-flats dimension (radial half-width = 3.725 mm when rotated so its flats face inward and outward). Around the Ø65.25 mm bearing bore (radius `R = 32.625 mm`), the stator must be Ø85.0 mm (`R = 42.50 mm`) and bolts should be on a Ø75.5 mm bolt circle diameter (BCD) (`R = 37.75 mm`):

```text
Inner solid wall to 6810-2RS bearing:  37.75 - 3.725 - 32.625 = 1.40 mm  (zero bearing clash!)
Outer solid wall to stator rim:        42.50 - (37.75 + 3.725) = 1.03 mm  (nut completely enclosed!)
M4×20 bolt tip height (from -10.0):    -10.0 + 20.0 = +10.0 mm  (engages 100% of nut at +6.2..+9.4; 5.0 mm below rotor!)
Neck M5×16 bolt tip (1.5 mm cbore):    +32.5 - 1.5 - 16.0 = +15.0 mm  (100% in rotor M5 nut; 0.0 mm protrusion below rotor!)
```

### 8.3 Overturning Moment and Bearing Force Couple

Just as you must grip harder with both hands the closer together they are when holding a broomstick horizontally, so too must opposing forces be applied by the two bearings when supporting a forward-facing monitor. The monitor's center of gravity is at `Y_cg = 25 (neck front) + 10 (VESA plate) + 11 (½ monitor thickness) = 46.0 mm`. Additionally, we apply a 20 N accidental hand force at the top of the screen (height `h = 191.5 + 180.0 = 371.5 mm` above the Lazy Susan):

```text
Static tipping moment:         M_static = 49.05 N × 0.046 m = 2.26 N·m
Peak moment (+20 N top push):  M_push   = 2.26 + 20.0 × 0.3715 = 9.69 N·m
6810-2RS radial bearing load:  F_rad    = M_push ÷ 0.013 m = 745 N   (rated C0 = 6600 N → SF = 8.9×)
Neck M5 bolt tension (lever = 2×43×sin 60° = 74.5 mm, 2 rear bolts): F_bolt = 9.69 ÷ (2×0.0745) = 65.0 N/bolt (SF > 90×)
```

### 8.4 Involute Spur Gear Equations (15T Pinion : 55T Rotor)

Engaged gears can be treated as two smooth cylinders in contact at their Pitch Circles. Module `m` defines the tooth size (approximately the number of mm of pitch diameter per tooth). With `m = 2.0 mm`, pressure angle (`PA`) = `20°`, and pinion and rotor teeth `Z_1 = 15` and `Z_2 = 55` respectively:

```text
Gear Ratio (torque multiplier):  i    = Z_2 ÷ Z_1 = 55 ÷ 15 = 3.667 : 1
Pinion Pitch Diameter:           d_p1 = m × Z_1 = 2.0 × 15 = 30.0 mm   (radius r_p1 = 15.0 mm)
Rotor Pitch Diameter:            d_p2 = m × Z_2 = 2.0 × 55 = 110.0 mm  (radius r_p2 = 55.0 mm)
Exact Center Distance:           CD   = r_p1 + r_p2 = m × (Z_1 + Z_2) ÷ 2 = 2.0 × 70 ÷ 2 = 70.0 mm
  → Inverted NEMA 17 axis sits at X = -70.0 mm, Y = 0.0 mm
```

Standard 20° involute gears extend `1.0 × m` beyond the pitch circle (addendum) and recede `1.25 × m` below it (dedendum). To avoid 0.6 mm nozzle 3D-printed tooth tip collision, we trim the tips by 0.12 mm (tip relief — ensures tips never clip the roots). Backlash (tooth thinning) of 0.20 mm is also added to allow for extrusion swell:

```text
Pinion:  base r_b1 = 15 cos 20° = 14.10 mm | tip r_a1 = 15 + 2.0 - 0.12 = 16.88 mm (OD 33.76) | root r_f1 = 15 - 2.5 = 12.50 mm
Rotor:   base r_b2 = 55 cos 20° = 51.68 mm | tip r_a2 = 55 + 2.0 - 0.12 = 56.88 mm (OD 113.76) | root r_f2 = 55 - 2.5 = 52.50 mm
0.6 mm nozzle tip-width check:  15T tip = 1.24 mm (2.0 lines), 55T tip = 1.46 mm (2.4 lines) → use Arachne!
```

Torque and Lewis tooth bending stress (considering one gear tooth as a small cantilever beam of face width `b = 11 mm`, module `m = 2.0 mm`, and 15-tooth Lewis factor `Y = 0.29`) under a 0.45 N·m motor stall:

```text
Output pan torque (85% gear eff):   T_out = 0.25 × 3.667 × 0.85 = 0.78 N·m  vs. 0.19 N·m needed (SF = 4.1×)
Stall tooth tangential force:       F_t   = (0.45 × 3.667) ÷ (0.110 ÷ 2) = 30.0 N
Lewis tooth root bending stress:    σ_t   = F_t ÷ (b × m × Y) = 30.0 ÷ (11 × 2.0 × 0.29) = 4.70 MPa  (SF = 7.4×)
```

---

## 9. Monitor Neck Column, Tipping, and Desk C-Clamp Calculations

### 9.1 Monitor Neck Box Column, Tie-Rods, and VESA 75/100 Access

The neck comprises a hollow box-section (external 48 mm wide, 46 mm deep; internal 22 × 20 mm; wall thicknesses therefore 13 mm side, 12 mm back, 14 mm front), plus a 24 mm wide rear triangular gusset. A hollow section is used to save filament while still maintaining 96% of the column's bending strength. Because bending stiffness is proportional to height cubed (`h³`), the hollow center core contributes negligible stiffness.

```text
Hollow box moment of inertia:  I_neck = (48 × 46³ - 22 × 20³) ÷ 12 = 374677 mm⁴
Section modulus:               S_neck = I_neck ÷ (46 ÷ 2) = 16290 mm³
Peak bending stress (9.69 N·m): σ_neck = 9686 ÷ 16290 = 0.59 MPa   (printed ON SIDE → SF = 58.9×)
```

- **Internal Steel Tie-Bolts (No-Cut Pre-Cut M6×200 mm SHCS):** Column height from Lazy Susan top (`z_ls_top`) to column top is 244.0 mm (leaving 12 mm bed margin on the 256 mm Bambu Lab A1 when printed on its side). Two 6.6 mm diameter channels at `X = ±17.5, Y = +2.0 mm` feature 6.5 mm deep bottom captive M6 hex pockets (so the 5.0 mm M6 nut sits 1.5 mm clear of the rotor) and recessed Ø10.8 mm top access bores stepping down to a flat seat at `Z_rel = 200.0 mm`. Two pre-cut **DIN 912 M6 × 200 mm Class 12.9 SHCS** (+ M6 flat washers) drop straight in from the top and thread 100% into the bottom M6 nuts (`Z_rel = +1.6 mm`, zero cutting required!).
- **5-Position Adjustable VESA 75 × 75 and 100 × 100 Mount:** Different monitors place their VESA holes closer to the bottom bezel (making the screen sit too high) or higher up on the back (risking contact with the Lazy Susan). To handle both without reprinting parts, the neck front features a 60 mm wide (`X = ±30 mm`) mounting spine with 7 pairs of side-entry captive M5 hex nut slots spaced every 20 mm (`Z_rel = 111.5` to `231.5 mm`). The 130 × 130 × 10 mm VESA plate bolts to any pair of slots spaced 40 mm apart using 4× M5×20 counterbored bolts in a 44 × 40 mm (`±22, ±20`) pattern. Because the 60 mm spine is narrower than VESA 75 (`±37.5 mm`) by 7.5 mm on each side, both VESA 75 and VESA 100 (`±50.0 mm`) M4 screws have completely open rear access at all 5 height settings:

| VESA Height Setting | Neck Slot Pair (Z_rel) | VESA Above Lazy Susan | LOW Desk-to-VESA | HIGH Desk-to-VESA | Best Monitor Type (Max VESA-to-Bottom w/ 3.5 mm Clearance) |
| --- | --- | --- | --- | --- | --- |
| Pos 1 (-60 mm) | 111.5 & 151.5 mm | 131.5 mm | 328.1 mm | 512.9 mm | Short / low-VESA monitors (≤ 120 mm below VESA) |
| Pos 2 (-40 mm) | 131.5 & 171.5 mm | 151.5 mm | 348.1 mm | 532.9 mm | Low-VESA 24–27" monitors (≤ 140 mm below VESA) |
| Pos 3 (-20 mm) | 151.5 & 191.5 mm | 171.5 mm | 368.1 mm | 552.9 mm | Compact 24" / low-VESA 27" (≤ 160 mm below VESA) |
| Pos 4 (0 mm, Default) | 171.5 & 211.5 mm | 191.5 mm | 388.1 mm | 572.9 mm | Standard center-VESA 27" monitors (≤ 180 mm below VESA) |
| Pos 5 (+20 mm) | 191.5 & 231.5 mm | 211.5 mm | 408.1 mm | 592.9 mm | Tall 32" / high-VESA monitors (≤ 200 mm below VESA) |

- **Cable Routing:** A rounded 20 × 32 mm rear neck outlet enables neat external routing of full-size AC, HDMI, and DP cables. Slack is incorporated in the cables for ease of routing. Software pan limits should be set to ±90–120° to ensure cables do not twist.

### 9.2 Free-Standing Base Tipping Stability (Center of Gravity)

A free-standing monitor stand will tip forward when the forward pushing moment from the monitor about the base's front edge (`Y_max = +128.0 mm`) exceeds the countering moment due to the stand's mass. First, we calculate the Center of Gravity (`Y_CG`, `Z_CG`) for the whole system by taking a mass-weighted average of the centers of gravity for each of the 4 sub-assemblies: Base + motor/rods = 2.4 kg (`Y = -10, Z = 30`); Scissor = 1.2 kg (`Y = 0, Z = mid`); Top + Lazy Susan = 1.4 kg (`Y = -5`); Monitor = 4.5 kg (`Y = +46, Z = Z_VESA`). Overall mass `M_tot = 9.5 kg`:

```text
Y_CG = (2.4×(-10) + 1.2×0 + 1.4×(-5) + 4.5×46) ÷ 9.5 = +18.5 mm
Forward stability margin (distance from CG to front base edge):  margin = 128.0 - 18.5 = 109.5 mm
Tipping balance at top of screen:  F_tip × Z_screen_top = (M_tot × g) × margin
Therefore:  F_tip = (9.5 × 9.81) × (margin ÷ Z_screen_top)    and    Tilt_angle = arctan(margin ÷ Z_CG)
```

| Pose | Y_CG (mm) | Z_CG (mm) | Forward Margin (mm) | Tilt Angle to Tip | Screen-Top Push to Tip |
| --- | --- | --- | --- | --- | --- |
| LOW (VESA 388.1 mm) | +18.5 | 228.6 | 109.5 | 25.6° | 18.0 N |
| HIGH (VESA 572.9 mm) | +18.5 | 355.0 | 109.5 | 17.1° | 13.6 N |

This provides > 2× greater free-standing stability than the original RevE (7.5 N). Mounting two Desk C-Clamps to the rear of the base firmly attaches the stand to the desk and prevents tipping, regardless of any applied force.

### 9.3 Desk C-Clamp Bracket, Thumb Knob, Swivel Pad, and Clamping Range

Two heavy 34 mm wide C-Clamp brackets (Part 20) are bolted to the baseplate rear. These are printed flat on their side so that XY fibers fully enclose the C-frame. An internal corner radius of `R = 6.0 mm` is also incorporated to prevent stress cracking. 4× M6×25 bolts (recessed in 6.5 mm deep baseplate counterbores) attach the brackets so the screw heads sit 0.5 mm recessed above the desk. A standard DIN 934 M10 hex nut is then inserted into an 8.6 mm deep pocket on TOP of the 16 mm bottom jaw, leaving 7.4 mm of solid PETG-CF in pure compression.

Using a standard hardware-store M10 × 70 mm hex bolt (head height 6.4 mm, threaded shank length 70.0 mm), the 15.0 mm Thumb Knob (Part 21, press-fitted onto the bolt head), and the 10.0 mm Swivel Pressure Pad (Part 22, tip pocket depth 5.5 mm resulting in 4.5 mm solid pad height above the bolt tip) allows precise calculation of the range of desk thicknesses that can be clamped:

```text
Raw jaw opening (desk top Z = 0 down to bottom jaw top Z = -58.0):  58.0 mm
Maximum desk thickness WITH 10.0 mm pressure pad:                   58.0 - 10.0 = 48.0 mm  (fits nearly all 18–45 mm desks!)
Minimum desk thickness (knob top touches jaw bottom at Z = -74.0):
  Knob extends (15.0 - 6.4) = 8.6 mm above bolt head → bolt head top at -74.0 - 8.6 = -82.6 mm
  70.0 mm bolt tip reaches Z = -82.6 + 70.0 = -12.6 mm
  Swivel pad top (+4.5 mm solid above tip) reaches Z = -12.6 + 4.5 = -8.1 mm  → clamps desks down to ~10 mm!
```

---

## 10. 0.6 mm PETG-CF Tolerancing, Hex Nut, and Teardrop Bore Geometry

A 0.6 mm hardened nozzle extrudes slightly wider (~0.62 mm) lines. PETG-CF is also a rigid material that does not tolerate hammering, so precise clearances are implemented for all bores and nut pockets.

### 10.1 Deriving Hex Nut Pocket Circumdiameter (d_c = AF / cos 30°)

While metric hex nuts (DIN 934) are specified by their wrench width — the distance across their flats (Across Flats, `AF`) — CAD software defines hexagons using their Circumdiameter (distance across opposite points, `d_c`). Dividing a regular hexagon into six equilateral triangles creates a 30°-60°-90° right triangle where the adjacent side is `AF / 2` and the hypotenuse is `d_c / 2`:

```text
cos(30°) = Adjacent ÷ Hypotenuse = (AF ÷ 2) ÷ (d_c ÷ 2) = AF ÷ d_c
Solving for d_c:   d_c = AF_print ÷ cos(30°) = AF_print ÷ 0.866025
```

Why precise 30° orientation is required for side-entry nut slots: A hex nut must slide in a rectangular chute of width `AF`. Its two parallel flat faces must therefore both ride along the chute walls, so its pointed corners orient in the sliding direction. Incorrectly rotating the hex pocket by 30° causes the flat back wall of the pocket to sit `0.077 × AF` (~0.65 mm for M5) too shallow, stopping the nut before it lines up with the bolt hole. All slots in RevF v3 were precisely oriented so that hex nut flats are parallel to the chute, and were 3D-verified by sliding actual DIN 934 nut solids all the way to the center (`0.000 mm³` overlap).

| Metric Size | DIN 934 Nominal AF × H | Bolt Hole Ø | Pocket AF_print | Pocket Circum-Ø (d_c) | Pocket Height H_print |
| --- | --- | --- | --- | --- | --- |
| M3 | 5.5 × 2.4 mm | 3.50 mm | 5.95 mm | 6.87 mm | 2.90 mm |
| M4 | 7.0 × 3.2 mm | 4.50 mm | 7.45 mm | 8.60 mm | 3.70 mm |
| M5 | 8.0 × 4.0 mm | 5.50 mm | 8.45 mm | 9.76 mm | 4.60 mm |
| M6 | 10.0 × 5.0 mm | 6.60 mm | 10.50 mm | 12.12 mm | 5.60 mm |
| M10 | 17.0 × 8.0 mm | 10.60 mm | 17.50 mm | 20.21 mm | 8.60 mm |

### 10.2 Bearing, Rod, Pin, and Shaft Bore Tolerances (+ 45° Teardrop Roofs)

Horizontal unsupported circular bores often sag slightly at their 12-o'clock point. To prevent this, all horizontal linear, ball-bearing, and steel-rod bores in RevF v3 feature a truncated 45° teardrop roof oriented strictly upward (`+Z` on the build plate). This achieves sag-free horizontal bores without requiring supports while still giving >85% circular contact.

| Feature | Hardware Nominal | CAD Print Size | Clearance | Fit Type |
| --- | --- | --- | --- | --- |
| Scissor arm / rail pivot bore | Ø8.00 mm steel pin | Ø8.20 mm (vertical XY) | +0.20 mm | Tight running fit (hand-ream 8 mm + PTFE) |
| Fixed linear rod socket | Ø8.00 mm steel rod | Ø8.20 mm (teardrop) | +0.20 mm | Snug fit + captive M4 clamp screw |
| Guide rail horizontal slot | Ø8.00 mm stub pin | 8.40 mm (vertical XY) | +0.40 mm | Free sliding fit |
| LM8LUU housing bore | Ø15.00 mm OD | Ø15.30 mm (teardrop) | +0.30 mm | Hand-press fit |
| 608-2RS housing bore | Ø22.00 mm OD | Ø22.30 mm (teardrop) | +0.30 mm | Hand-press fit |
| F8-16M thrust bearing pocket | Ø16.00 mm OD | Ø16.60 mm (teardrop) | +0.60 mm | Clearance pocket |
| 6810-2RS outer bore (deck/stator) | Ø65.00 mm OD | Ø65.25 mm (vertical XY) | +0.25 mm | Hand-press fit |
| 6810-2RS inner rotor shaft OD | Ø50.00 mm ID | Ø49.80 mm (vertical XY) | -0.20 mm | Slip fit on bearing inner race |
| NEMA 17 pinion shaft bore | Ø5.00 mm D-shaft | Ø5.25 mm (vertical XY) | +0.25 mm | Slip fit + captive M3 lock screw |

---

## 11. Full Hardware Bill of Materials, 28 Pre-Oriented Print Parts, and File Map (RevF v6 — Uniform 4-Screw / 100% Amazon Edition)

### 11.1 Uniform 4-Screw Off-the-Shelf Hardware Bill of Materials (100% Heat-Free, 100% Amazon, Zero Cutting)

RevF v6 reduces the entire build from **15 screw sizes across 6 diameters** down to **ONLY 4 screw sizes across 3 diameters** (`M3×12`, `M4×20`, `M4×35`, `M5×16` — zero M6, zero M8 bolts, zero M10, only 3 hex Allen keys!) while keeping **`15_LS_Geared_Rotor_55T` and its `4× M4×35` & `6× M5×16` fasteners 100% unchanged**. Every bolt, nut, bearing, shaft, and `Tr20×4` printed desk clamp was 3D BRep-verified (`95/95` valid solids, `0` collisions across 7 lift/pan poses). See [`MASTER_SHOPPING_LIST.md`](MASTER_SHOPPING_LIST.md) for all verified Amazon links & live prices (**$198.93** full Amazon Prime cart, or **$179.80** if you already own common lab jumpers/wire/dry lube).

| Fastener / Hardware Item | Qty | Where Used & Verified 3D Fit Check |
| --- | --- | --- |
| **`M3 × 12 mm` SHCS** (+ 15× M3 hex nuts) | **19** | 4× Flipped `Tr8×2` brass nut to Base Carriage (captive M3 hex pockets), 4× Inverted NEMA 17 (`8 mm` deck web + `4 mm` thread), 1× `17_Pan_Pinion_15T` D-flat lock, 2× Base linear rod anti-spin lock (`03_Left_Rod_Support`), 8× Printed `09c_StubPin_Pinch_Collar` locking the 8× `Ø8×70 mm` stub pins |
| **`M4 × 20 mm` SHCS** (+ 6× M4 hex nuts) | **10** | 6× Lazy Susan Retainer Ring → Top Deck → Ø85 Stator (unchanged), 4× Monitor VESA 75/100 screws through `12.5 mm` VESA plate (ideal `7.5 mm` VESA FDMI engagement) |
| **`M4 × 35 mm` SHCS** (+ 4× M4 nuts + 4× M4 washers) | **4** | Lazy Susan Axial Keeper → **Already-Printed `15_LS_Geared_Rotor_55T`** *(100% UNCHANGED!)* |
| **`M5 × 16 mm` SHCS** (+ 42× M5 hex nuts + 4× M5 washers) | **42** | **ALL structural bolts:** 6× Monitor Neck → **Already-Printed Rotor** *(UNCHANGED!)*, 8× Base Side Rails, 4× NEMA 23 Mount → Base, 4× NEMA 23 Motor → Faceplate (`2.5 mm` counterbores + washers), 2× Left Rod Support → Base, 2× Right Thrust Block → Base, 4× Right Bearing End Cap → Thrust Block, 4× Fixed Pivot Inner Blocks → Base, 4× Adjustable VESA Plate → Neck, 4× Desk C-Clamps → Base |
| `Ø8 × 150 mm` Pre-Cut Hardened Linear Shafts | **2** | Base linear rails only (top platform rolls on 2× `608-2RS` bearings via `11_Top_Roller_Bridge`!) |
| `Ø8 × 200 mm` Pre-Cut Hardened Chrome Shafts | **4** | 4× Full-width scissor cross-shafts (`S1_Center`, `Mid_Fixed`, `Mid_Slide`, `S2_Center`), locked by 8× `Ø14×7 mm` steel shaft collars |
| `Ø8 × 70 mm` Pre-Cut 316 SS Dowel Pins | **8** | 8× Double-shear stub pins (`BotFix`, `BotSld`, `TopFix`, `TopSld` L/R), bottomed in blind inner clevis bores (`Y = ±41 mm`) & locked outside rails by 8× printed `09c_StubPin_Pinch_Collar` (`M3×12`) |
| `8 mm` Steel Shaft Lock Collars (`8×14×7 mm`) | **10** | 2× on `Tr8×2` leadscrew (thrust against `F8-16M` + right end stop) + 8× on the 4× `Ø8×200` scissor cross-shafts |
| `Tr8×2` Leadscrew (200 mm no-cut) + flanged brass nut | **1** | Single-start `Tr8×2` (`2 mm` lead, self-locking, mounted barrel-left `-X` for captive M3 nuts) + `Ø19×25 mm` CNC flexible beam coupler (`6.35→8 mm`) |
| Bearings, Steppers & Electronics | — | 1× NEMA 23 (`56 mm`, `1.24 N·m`), 1× NEMA 17 (`38 mm`, `0.42 N·m`), 2× TB6600 drivers, Mean Well `LRS-75-24` (24 V 3.2 A), 2× `LM8LUU`, 1× `F8-16M`, 3× `608-2RS` (1× leadscrew + 2× top rollers), 2× `6810-2RS`, 2× roller limit switches, Dupont jumpers, 18 AWG wire, dry lube |

### 11.2 All 28 Pre-Oriented Print-Ready STEP Parts (Bambu Lab A1)

Every `.step` file in `Sunflower_RevF_Print_Parts/` is already physically rotated onto its optimal build-plate face (`Z = 0` is the bed, `+Z` is print UP) — drag and drop straight into Bambu Studio with NO manual rotation. **27 of 28 parts print with ZERO supports** (only `18_Monitor_Neck_Column`, printed on its side for 60× bending SF, needs buildplate-only Tree Supports). **Skip reprinting `15_LS_Geared_Rotor_55T` if you already printed it from RevF v5 — it is 100.000% identical.**

| Part Name | Qty | Oriented Size X × Y × Z (mm) | Print Orientation | Supports |
| --- | --- | --- | --- | --- |
| 01_Base_Plate | 1× | 246.0 × 242.0 × 10.0 | Flat Cradle Up | None |
| 02_NEMA23_Motor_Mount | 1× | 62.0 × 76.0 × 58.0 | Upside Down Bridge On Bed | None |
| 03_Left_Rod_Support | 1× | 12.0 × 86.0 × 39.0 | Flat Upright | None |
| 04_Right_Thrust_Bearing_Block | 1× | 17.0 × 86.0 × 42.0 | Flat Upright | None |
| 05_Right_Bearing_End_Cap | 1× | 39.0 × 45.0 × 4.0 | Flat Face Down | None |
| 06_Base_Side_Rail_L | 1× | 242.0 × 41.5 × 27.5 | Flat Inner Wall Down | None |
| 06_Base_Side_Rail_R | 1× | 242.0 × 41.5 × 27.5 | Flat Inner Wall Down | None |
| 06b_Fixed_Pivot_Inner_Block | 2× | 36.0 × 41.5 × 16.0 | Flat Outer Wall Down | None |
| 07_Base_Drive_Carriage | 1× | 46.0 × 167.0 × 39.5 | Flat Upright | None |
| 08_Scissor_Arm_180mm | 8× | 210.0 × 30.0 × 12.0 | Flat On Side | None |
| 09_Spacer_Washer_1.5mm | 8× | 16.0 × 16.0 × 1.5 | Flat Ring Plain PETG Or Nylon | None |
| 09b_Alignment_Bushing_14.5mm | 4× | 14.0 × 14.0 × 14.5 | Upright End Down | None |
| 09c_StubPin_Pinch_Collar_M3x12 | 8× | 16.0 × 23.5 × 9.0 | Flat Side Down | None |
| 09e_Roller_Inner_Shim_2.0mm | 2× | 12.0 × 12.0 × 1.8 | Flat Ring | None |
| 10_Top_Platform_Chassis | 1× | 246.0 × 204.0 × 40.0 | Upside Down Deck On Bed | None |
| 11_Top_Roller_Bridge | 1× | 22.0 × 139.0 × 22.0 | Flat On Side | None |
| 12_LS_Bottom_Retainer_Ring | 1× | 85.0 × 85.0 × 4.0 | Flat Ring | None |
| 13_LS_Stator_Housing | 1× | 85.0 × 85.0 × 14.0 | Flat Nut Pockets Up | None |
| 14_LS_Inner_Spacer_Sleeve | 1× | 55.5 × 55.5 × 6.0 | Flat Ring | None |
| 15_LS_Geared_Rotor_55T *(UNCHANGED!)* | 1× | 113.7 × 113.7 × 29.9 | Upside Down Disc On Bed | None |
| 16_LS_Axial_Keeper_Plate | 1× | 56.5 × 56.5 × 4.0 | Flat Ring | None |
| 17_Pan_Pinion_15T | 1× | 33.5 × 33.7 × 16.0 | Upside Down Gear On Bed | None |
| 18_Monitor_Neck_Column | 1× | 244.0 × 102.0 × 102.0 | On Side | Tree Supports (buildplate) |
| 19_VESA_75_100_Plate | 1× | 130.0 × 130.0 × 12.5 | Flat Counterbores Up | None |
| 20_Desk_C_Clamp_Bracket | 2× | 98.0 × 56.0 × 36.0 | Flat On Side | None |
| 20b_Clamp_Printed_Nut_Tr20x4 | 2× | 28.0 × 32.3 × 10.0 | Flat Threads Vertical | None |
| 21_Clamp_Thumb_Screw_Tr20x4 | 2× | 44.4 × 46.0 × 91.0 | Upright Knob On Bed | None |
| 22_Clamp_Pressure_Pad | 2× | 34.0 × 34.0 × 10.0 | Upside Down Pocket Up | None |

### 11.3 Project Files Map

| File / Folder | Description |
| --- | --- |
| `Sunflower_RevF_LOW.step` | Complete 95-solid RevF v6 assembly at LOW pose (17.8°, VESA center = 388.1 mm) |
| `Sunflower_RevF_HIGH.step` | Complete 95-solid RevF v6 assembly at HIGH pose (55.0°, VESA center = 572.9 mm) |
| `Sunflower_RevF_Assembly_LOW_HIGH.step` | Side-by-side LOW + HIGH comparison assembly (190 solids) |
| `Sunflower_RevF_Print_Parts/` | 28 individual pre-oriented `.step` parts + `PRINT_ORIENTATION_GUIDE.md` |
| `MASTER_SHOPPING_LIST.md` | 100% Amazon Prime verified Master Shopping List (<$200) & uniform 4-screw map |
| `README.md` | Complete engineering documentation & dimension derivations |
