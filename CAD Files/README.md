# Sunflower RevF v3 — Engineering Documentation & Complete Dimension Derivations

*Motorized 2-Stage Coupled Scissor Lift + Motorized Lazy Susan Monitor Arm*

This document explains every single dimension, geometric formula, and physics calculation used to design Sunflower RevF v3. It is written from first principles so that anyone — even with zero prior background in statics, mechanical engineering, or 3D-printed machine design — can follow exactly where every number and equation comes from.

Manufacturing Specification: Bambu Lab A1 (256 × 256 × 256 mm build volume), 0.6 mm hardened steel nozzle, Bambu PETG-CF filament (datasheet XY tensile yield = 35 MPa), 100% heat-free assembly using standard drop-in DIN 934 metric hex nuts.

---

## 1. Coordinate System, Units, and Basic Physics Primer

Before deriving any dimensions, we define the 3D coordinate system and the handful of everyday physics ideas used throughout this document.

### 1.1 Coordinate Axes (How Positions Are Measured)

Every part in the CAD model lives in a fixed 3D grid measured in millimeters (mm):

- Z = 0 mm is the flat top surface of the desk. Moving upward is +Z; moving below the desk top (for the C-clamp jaw) is -Z.
- X = 0 mm is the left-to-right center of the base plate. Moving right (from the NEMA 23 motor toward the leadscrew thrust bearing) is +X; moving left is -X.
- Y = 0 mm is the center plane of the leadscrew and scissor mechanism. Moving forward toward the person sitting at the desk (where the monitor hangs) is +Y; moving backward toward the rear desk edge is -Y.

### 1.2 Five Physics & Geometry Rules Used Everywhere in This Document

- **Weight vs. Mass (Newtons):** Mass in kilograms (kg) is how much matter an object has. Gravity pulls downward on every kilogram with 9.81 Newtons (N) of force. Formula: Weight W = mass × 9.81.
- **Right-Triangle Trigonometry (sin, cos, tan):** For any tilted bar of length L making an angle θ with the flat floor, the horizontal shadow (adjacent side) is L × cos(θ), the vertical height (opposite side) is L × sin(θ), and the slope (rise divided by run) is tan(θ) = sin(θ) ÷ cos(θ).
- **Torque / Bending Moment (N·m or N·mm):** Pushing on a wrench or lever creates a twisting force equal to Force × Perpendicular Distance. Formula: M = F × d. Pushing twice as far from a hinge creates twice the twist.
- **Stress (MPa):** Stress measures how concentrated a force is inside a solid material. Formula: Stress σ = Force ÷ Area. One megapascal (1 MPa) equals exactly 1 Newton spread over 1 square millimeter (1 N/mm²). If the stress stays well below the plastic's breaking/yield strength (35 MPa for PETG-CF), the part will not break.
- **Safety Factor (SF):** How many times stronger a part is than the load it carries. Formula: SF = Strength ÷ Actual Stress (or Rated Load ÷ Actual Load). An SF of 2.0× means the part can hold twice the design load before failing.

---

## 2. Starting Design Inputs and Hardware Constraints

A mechanical design always starts from fixed real-world boundaries: the printer bed size, the monitor being held, ergonomics for a seated person, and the off-the-shelf (COTS) motors, bearings, and steel rods you are bolting together.

| Input / Hardware | Fixed Dimension / Rating | Why It Constrains the Design |
| --- | --- | --- |
| Bambu Lab A1 Print Bed | 256 × 256 × 256 mm | Max printed base kept to 246 × 238 mm (≥ 10 mm edge margin + clears front prime line) |
| Nozzle & Filament | 0.6 mm hardened steel, PETG-CF | Bambu PETG-CF XY yield = 35 MPa; needs +0.20–0.40 mm bore clearances & teardrop hole roofs |
| School-Lab Fasteners | Standard DIN 934 hex nuts (M3–M10) | No heat-set insert press (255–265°C); every joint uses drop-in captive nuts or through-bolts |
| Ergonomic VESA Target | 360–400 mm minimum above desk | Places center of a 27-inch monitor near seated desk eye level with optimal travel upward |
| Reference 27-inch Monitor | 610 W × 360 H × 22 T mm, 5.0 kg | Half-height = 180.0 mm below VESA center; bottom bezel must clear Lazy Susan across pan |
| NEMA 23 Lift Motor | 57.2 × 57.2 × 56 mm, Ø6.35 × 21 mm shaft | 47.14 mm M5 bolt square, Ø38.1 × 1.6 mm pilot; ≥ 1.26 N·m holding (~1.0 N·m dynamic) |
| T8×2 Leadscrew + Brass Nut | Ø8 mm, lead l = 2.0 mm, mean Ø d_m = 7.0 mm | Single-start self-locking screw; brass nut flange Ø22 × 3.5 mm, 4× M3 on Ø16 BCD |
| Jaw Shaft Coupler | Ø19 × 25 mm (6.35 mm → 8.0 mm) | Connects NEMA 23 motor shaft to T8×2 leadscrew |
| LM8LUU Linear Bearings (4×) | Ø8 ID × Ø15 OD × 45 mm long | Long 45 mm sleeves prevent jamming; static load rating C0 = 780 N each |
| Leadscrew Support Bearings | F8-16M (8×16×5) + 608-2RS (8×22×7) | F8-16M carries 100% axial thrust (C0 = 3800 N); 608-2RS supports radial alignment |
| Lazy Susan Bearings (2×) | 6810-2RS (Ø50 ID × Ø65 OD × 7 mm) | Two bearings spaced 13 mm apart resist forward monitor tilt; C0 = 6600 N each |
| NEMA 17 Pan Motor | 42.3 × 42.3 × 34 mm, Ø5 × 23 mm D-shaft | 31.0 mm M3 bolt square, Ø22 × 2 mm pilot; ≥ 0.25 N·m slow dynamic torque |
| Hardened Steel Shafts | Ø8.0 mm ground steel rod | Linear rails, 4× full-width cross-shafts (166 mm), and 8× double-shear stub pins (57 mm) |

---

## 3. Scissor Lift Geometry and Height Stack-Up Derivation

This section derives how low the monitor can go, how high it rises, how far the motor carriage must slide, and why every vertical thickness in the stack has its exact value.

### 3.1 Why the Bottom Drive Axis Is Exactly Z_bot = 35.0 mm (Zero-Binding Geometry)

Imagine pushing a dresser drawer from a handle mounted way above the drawer slides: the pushing force creates a twisting moment that jams the slides against the rails. In the original RevE design, the leadscrew pushed far below the scissor pivot, creating a 45.6 N·m jamming torque on short bearings.

To reduce that jamming torque to exactly zero, we place four things on the EXACT same horizontal height plane Z_bot: the NEMA 23 shaft center, the T8×2 leadscrew center, both Ø8 mm linear guide rods, and both bottom scissor pivot pins. Because the vertical distance e between the pushing force and the resisting pin is 0.0 mm:

```text
Binding Moment = Horizontal Force × Vertical Offset (e)
Binding Moment = F_screw × 0.0 mm = 0.0 N·m   (zero drawer-binding!)
```

Now we find the lowest possible Z_bot that fits the 57.2 mm tall NEMA 23 motor inside the 10.0 mm thick base plate. We carve a 4.0 mm deep motor pocket into the top of the base plate (from Z = 10.0 down to Z = 6.0 mm), leaving a strong 6.0 mm solid floor under the motor:

```text
Base plate floor under motor cradle = 10.0 - 4.0 = 6.0 mm
Half the height of a NEMA 23 motor  = 57.2 ÷ 2   = 28.6 mm
Bottom air clearance under motor    = 0.4 mm
Z_bot = 6.0 + 28.6 + 0.4 = 35.0 mm
```

### 3.2 How a 2-Stage Coupled Scissor Lift Moves (Right-Triangle Derivation)

Think of a single scissor stage as an X made of two identical flat bars of center-to-center length L = 180.0 mm pinned together at their exact midpoint (90.0 mm from each end). The left bottom pin stays fixed at X_fixed = -102.0 mm, while the right bottom pin slides left and right along the leadscrew.

Look at the right triangle formed by ONE arm extending from the bottom pin up to the mid-stage pin at angle θ above horizontal:

- Hypotenuse (the arm itself) = L = 180.0 mm
- **Horizontal base of the triangle (how far right the sliding pin sits from the fixed pin):** dx = L × cos(θ)
- **Vertical height of the triangle (how high ONE stage lifts):** dz = L × sin(θ)

Because we stack TWO identical coupled stages on top of each other (Stage 1 rises by dz, and Stage 2 shares the same horizontal width dx so it MUST make the exact same angle θ and also rise by dz), the total vertical rise from bottom pivot to top pivot is simply 2 × dz:

```text
Horizontal span:        dx(θ)      = L × cos(θ)         = 180.0 × cos(θ)
Sliding carriage X:     X_slide(θ) = X_fixed + dx(θ)    = -102.0 + 180.0 × cos(θ)
Middle pivot height:    Z_mid(θ)   = Z_bot + dz(θ)      = 35.0 + 180.0 × sin(θ)
Top pivot height:       Z_top(θ)   = Z_bot + 2 × dz(θ)  = 35.0 + 360.0 × sin(θ)
```

Why choose θ_LOW = 17.8° and θ_HIGH = 55.0°? If θ goes too close to 0°, the lifting force blows up toward infinity (1 ÷ tan(θ) → ∞) and stalls the motor; 17.8° keeps the monitor right inside your 360–400 mm minimum target while keeping motor torque well inside NEMA 23 capability. At the top end, 55.0° pulls the carriage left as far as it can go while still leaving 8.24 mm of safety margin before hitting the left rod support block.

Plugging θ_LOW = 17.8° (cos 17.8° = 0.95213, sin 17.8° = 0.30570) into the four equations:

```text
dx_LOW      = 180.0 × 0.95213 = 171.38 mm
X_slide_LOW = -102.0 + 171.38 = +69.38 mm
dz_LOW      = 180.0 × 0.30570 = 55.03 mm
Z_mid_LOW   = 35.0 + 55.03 = 90.03 mm
Z_top_LOW   = 35.0 + 2 × 55.03 = 145.05 mm
```

Plugging θ_HIGH = 55.0° (cos 55.0° = 0.57358, sin 55.0° = 0.81915) into the four equations:

```text
dx_HIGH      = 180.0 × 0.57358 = 103.24 mm
X_slide_HIGH = -102.0 + 103.24 = +1.24 mm
dz_HIGH      = 180.0 × 0.81915 = 147.45 mm
Z_mid_HIGH   = 35.0 + 147.45 = 182.45 mm
Z_top_HIGH   = 35.0 + 2 × 147.45 = 329.89 mm
```

Subtracting LOW from HIGH gives the exact leadscrew stroke and vertical lift travel:

```text
Horizontal Carriage Stroke:  S  = X_slide_LOW - X_slide_HIGH = 69.38 - 1.24 = 68.14 mm
Vertical Lift Travel:        ΔZ = Z_top_HIGH - Z_top_LOW     = 329.89 - 145.05 = 184.84 mm
```

### 3.3 Full Desk-to-Monitor Height Stack-Up (Adding Every Layer Above Z_top)

Everything bolted on top of the scissor platform moves up and down rigidly as a single block. To get the final VESA center height, we simply add the thickness of each layer above Z_top:

- **Top deck underside clearance (DECK_CLEAR = 17.0 mm):** Each scissor arm is 30.0 mm wide with a semicircular rounded end of radius R = 30.0 ÷ 2 = 15.0 mm. Adding a 2.0 mm air gap so the spinning arm ends never rub the underside of the top platform gives 15.0 + 2.0 = 17.0 mm.
- **Top deck plate thickness (DECK_T = 10.0 mm):** Thick enough to carry the 6.0 mm bearing recess plus the 4.0 mm underside retainer ring pocket flush inside the plate (6.0 + 4.0 = 10.0 mm).
- **Lazy Susan height above top deck (LS_H_ABOVE_DECK = 24.5 mm):** Lower 6810-2RS protrudes 1.0 mm above the deck + 6.0 mm spacer shoulder + 7.0 mm upper 6810-2RS + 1.0 mm non-rubbing air gap + 9.5 mm rotor top disc = 1.0 + 6.0 + 7.0 + 1.0 + 9.5 = 24.5 mm.
- **Monitor neck height to VESA center (NECK_TO_VESA_H = 191.5 mm):** A standard 27-inch monitor is 360.0 mm tall, so its bottom bezel hangs 360.0 ÷ 2 = 180.0 mm below the VESA center hole. The neck base flange is 8.0 mm tall on top of the Lazy Susan. Adding a 3.5 mm visual/tilt clearance gap above the flange gives 180.0 + 8.0 + 3.5 = 191.5 mm.

| Height Level (Above Desk Z = 0) | Addition Formula | LOW (17.8°) | HIGH (55.0°) |
| --- | --- | --- | --- |
| Bottom drive axis (Z_bot) | 6.0 + 28.6 + 0.4 | 35.00 mm | 35.00 mm |
| Mid-stage pivot (Z_mid) | Z_bot + 180 × sin(θ) | 90.03 mm | 182.45 mm |
| Top scissor pivot (Z_top) | Z_bot + 360 × sin(θ) | 145.05 mm | 329.89 mm |
| Top deck underside | Z_top + 17.0 | 162.05 mm | 346.89 mm |
| Top deck top surface (Z_deck_top) | Z_top + 17.0 + 10.0 | 172.05 mm | 356.89 mm |
| Lazy Susan rotor top (Z_ls_top) | Z_deck_top + 24.5 | 196.55 mm | 381.39 mm |
| Neck base flange top | Z_ls_top + 8.0 | 204.55 mm | 389.39 mm |
| VESA 75/100 Center (Z_VESA) | Z_ls_top + 191.5 | 388.05 mm | 572.89 mm |
| 27-inch Monitor Bottom Edge | Z_VESA - 180.0 | 208.05 mm | 392.89 mm |
| 27-inch Monitor Top Edge | Z_VESA + 180.0 | 568.05 mm | 752.89 mm |

Result: VESA center moves smoothly from 388.1 mm (inside the 360–400 mm minimum goal) up to 572.9 mm (184.8 mm total travel). At LOW, a 27-inch monitor clears the neck flange by 3.50 mm and clears the Lazy Susan top by 11.50 mm across pan.

---

## 4. Base X-Axis Drive Train Layout and Cut Hardware Lengths

The base plate is 246.0 mm wide along X (from X = -123.0 mm to +123.0 mm), leaving 10.0 mm of safety margin inside the 256 mm Bambu Lab A1 print bed. Every component on the leadscrew axis is laid out end-to-end so nothing collides:

| Component Along X | X Span (mm) | Length (mm) | How Its Position Was Derived |
| --- | --- | --- | --- |
| NEMA 23 Motor Body | [-123.0, -67.0] | 56.0 | Starts flush at left edge -123.0; open back allows longer 76 mm motors |
| NEMA 23 Faceplate | [-67.0, -59.0] | 8.0 | Motor shaft is 21.0 mm long, so 21.0 - 8.0 = 13.0 mm sticks out (to X = -46.0) |
| Ø19 Jaw Coupler | [-56.0, -31.0] | 25.0 | Leaves 3.0 mm air gap past faceplate; grips 10 mm of motor shaft & 12 mm of T8 |
| Left Linear Rod Support | [-42.0, -30.0] | 12.0 | Straddles coupler using a 32 mm wide center cutout (clears Ø19 coupler by 6.5 mm/side) |
| Drive Carriage at HIGH | [-21.76, 24.24] | 46.0 | Center +1.24 ± 23.0 (fits 45 mm LM8LUU); clears Left Support by 8.24 mm |
| Drive Carriage at LOW | [46.38, 92.38] | 46.0 | Center +69.38 ± 23.0; clears M8 thrust collar at +96.0 by 3.62 mm |
| M8 Thrust Collar | [+96.0, +102.0] | 6.0 | Clamps onto T8 screw and presses directly against F8-16M thrust bearing |
| Right Thrust Block | [+102.0, +119.0] | 17.0 | 5.0 mm F8-16M pocket [102..107] + 5.0 mm solid wall [107..112] + 7.0 mm 608 [112..119] |
| Right Bearing End Cap | [+119.0, +123.0] | 4.0 | Retains 608-2RS outer race via 4× M4×25 through-bolts; flush at +123.0 |

### 4.1 Guide Slot and Cut Rod / Leadscrew Length Derivations

Once the X coordinates of every support block are known, every slot length and steel rod cut length is pure subtraction (right end minus left end):

- **Guide Rail Slot (Base and Top Rails):** The sliding pin center moves from X = +1.24 mm (HIGH) to +69.38 mm (LOW). We cut the slot pin-center travel from X = 0.0 to 72.0 mm (midpoint X = 36.0 mm, travel = 72.0 mm), leaving 1.24 mm safety margin on the left and 2.62 mm on the right. Including the rounded ends of width 8.40 mm, the total slot cutout is 72.0 + 8.40 = 80.40 mm.
- **T8×2 Leadscrew Cut Length:** Starts 12.0 mm inside the coupler at X = -43.0 mm and ends inside the end-cap clearance hole at X = +122.5 mm → 122.5 - (-43.0) = 165.5 mm (cut to 166 mm).
- **Base Ø8 mm Linear Rods (2×):** Seated 9.5 mm into the Left Rod Support (X = -39.5 mm) to 13.0 mm into the Right Thrust Block (X = +115.0 mm) → 115.0 - (-39.5) = 154.5 mm (cut to 155 mm).
- **Top Ø8 mm Linear Rods (2×):** The top-left rod block sits at X = [-46.0, -37.0] and Y = ±[22.5, 35.5] so its inner corner radius √(37.0² + 22.5²) = 43.30 mm clears the Ø85.5 mm Lazy Susan retainer pocket (R = 42.75 mm) while staying 2.85 mm clear of the inverted NEMA 17 body (X_max = -48.85 mm). The rod spans X = -43.5 to +113.5 mm → 113.5 - (-43.5) = 157.0 mm (cut to 157 mm).

---

## 5. Y-Axis Stack-Up, Double-Shear Pin Support, and Motion Clearances

The base plate spans Y = -110.0 mm (back) to +128.0 mm (front) = 238.0 mm deep, staying 18.0 mm inside the 256 mm A1 bed so it clears the front prime line while shifting the footprint +9.0 mm forward under the monitor for tipping stability. The scissor mechanism itself is mirror-symmetric across Y = 0:

| Layer (From Y = 0 Outward on ±Y) | Y Range (mm) | Width (mm) | Why This Width Exists |
| --- | --- | --- | --- |
| Leadscrew & Rear Nut Bore | [0.0, 12.0] | Ø24.0 | Clears Ø22.6 mm brass nut flange and lets you reach the 4× M3 nuts from behind |
| Carriage Solid Center Web | [12.0, 19.35] | 7.35 | 27.0 - (15.30 ÷ 2) - 12.0 = 7.35 mm solid plastic wall between screw & bearing |
| Linear Guide Rod + LM8LUU | Center Y = ±27.0 | Ø15.30 bore | LM8LUU OD is 15.0 mm; top carriage sleeves are 22 mm wide (3.35 mm side walls) |
| Inner Fixed Block / Carriage Inner Ear | [40.0, 52.0] / [38.0, 52.0] | 12.0 / 14.0 | Inner half of the double-shear pin support |
| Inner Running Air Gap | [52.0, 54.0] | 2.0 | Guarantees zero rubbing between scissor arms and carriage / inner block |
| Inner Scissor Arm Plane | [54.0, 66.0] | 12.0 | Holds Stage 1 drive arm (BotSld → MidFix) and Stage 2 arm (MidSld → TopFix) |
| Spacer Washer (Plain PETG/Nylon) | [66.0, 67.5] | 1.5 | Separates crossed inner and outer arms; avoids rough CF-on-CF grinding |
| Outer Scissor Arm / Carriage Outer Ear | [67.5, 79.5] / [68.0, 79.5] | 12.0 / 11.5 | Holds Stage 1 fixed arm & Stage 2 slide arm; at BotSld, holds Carriage Outer Ear |
| Outer Running Air Gap | [79.5, 81.5] | 2.0 | Prevents outer arm and carriage yoke from rubbing against guide rail wall |
| Outer Guide Rail Wall | [81.5, 95.5] | 14.0 | Thick side wall housing the closed fixed pivot bore and 8.4 mm guide slot |
| Base Rail Mounting Lugs | [95.5, 109.0] | 13.5 | 4× M5 bolts per rail at Y = ±102.0 mm (1.0 mm inside rear edge Y = -110) |

### 5.1 Why Double-Shear Matters (Diving Board vs. Bridge Analogy)

A horizontal guide slot in the outer side rail can push up and down (Z), so it supports vertical weight on both ends of a sliding pin. However, because the pin is free to slide left and right inside a horizontal slot, the rail slot provides ZERO sideways (X) support to the pin.

In an earlier prototype (RevF v2), the bottom driving arm sat in the outer lane (Y = 67.5..79.5, centered 28.5 mm away from the middle of the carriage pin hole). That turned the pin into a diving board (cantilever) held only at one end! Under the worst-case front-side load (480 N when the monitor sits forward), the lever arm bent the pin into the outer edge of the 14 mm plastic hole:

```text
Cantilever edge bearing stress formula:  p_max = F ÷ (d × L_b) + 6 × (F × a) ÷ (d × L_b²)
Old single-ended pin (L_b = 14 mm, a = 28.5 mm): p_max = 480÷(8×14) + 6×480×28.5÷(8×14²) = 56.6 MPa  (> 35 MPa FAIL!)
```

RevF v3 fixes this completely by swapping the bottom driving arm into the INNER lane (Y = [54, 66]) and extending the Base Drive Carriage into a U-shaped yoke with an outer ear at Y = [68.0, 79.5] connected underneath by a 6.0 mm solid bridge (Z = 12.5..18.5, clearing the arm's rounded bottom at Z = 20.0 by 1.5 mm). Now the pin acts like a bridge supported symmetrically on BOTH sides of the arm (14.0 + 11.5 = 25.5 mm total bearing length, zero cantilever moment):

```text
Double-shear uniform bearing stress:  p_yoke = F ÷ (d × L_total)
RevF v3 double-shear yoke:            p_yoke = 480 ÷ (8.0 × 25.5) = 2.35 MPa   (SF = 35.0 ÷ 2.35 = 14.9× PASS!)
```

### 5.2 Steel Shaft, Stub Pin, and Alignment Bushing Cut Lengths

- **4× Full-Width Cross-Shafts (S1 Center, Mid Fixed, Mid Slide, S2 Center):** Span Y = -83.0 to +83.0 mm → 166.0 mm long. Outer arms stop at ±79.5 mm, leaving 3.5 mm per side for 8 mm E-clips.
- **8× Double-Shear Stub Pins (Bot/Top Fixed & Sliding, L/R):** Span Y = ±40.5 to ±97.5 mm → 57.0 mm long (spans inner block at 40 mm through outer rail at 95.5 mm + 2.0 mm overhang for E-clips).
- **6× Alignment Bushings (Part 09b, Ø14 OD × Ø8.4 ID × 14.5 mm long):** Used on BotFix, TopFix, and TopSld (2× each) to occupy the empty arm lane with 0.5 mm clearance per end so arms cannot wander sideways. BotSld needs none because the Base Carriage outer ear fills [68.0, 79.5].

### 5.3 Continuous 100-Step Motion Clearance Verification (17.8° to 55.0°)

Every moving shaft, carriage, and motor was swept across 100 intermediate angles from 17.8° to 55.0° (and confirmed with full 3D solid-vs-solid Boolean collision checks at 13 lift/pan poses → 0 interferences):

| Clearance Pair Checked Across Entire Stroke | Minimum Gap (mm) | Status |
| --- | --- | --- |
| Base carriage to left rod support (X) | 8.24 mm | PASS |
| Base carriage to jaw coupler (X) | 9.24 mm | PASS |
| Base carriage to M8 thrust collar (X) | 3.62 mm | PASS |
| Top carriage to top-left rod block (X) | 15.24 mm | PASS |
| Top carriage to top-right rod block (X) | 9.62 mm | PASS |
| NEMA 17 body to top-left rod block (X) | 2.85 mm | PASS |
| NEMA 17 body to fixed pivot shaft (X) | 6.85 mm | PASS |
| NEMA 17 bottom to NEMA 23 top (Z) | 68.45 mm | PASS |
| Stage 1 center shaft to base carriage top (Z) | 6.51 mm | PASS |
| Stage 2 center shaft to top carriage bottom (Z) | 10.51 mm | PASS |
| Mid-fixed shaft to NEMA 17 bottom (Z) | 38.03 mm | PASS |
| Mid-slide shaft to base carriage top (Z) | 34.03 mm | PASS |
| Mid-slide shaft to top carriage bottom (Z) | 38.03 mm | PASS |
| Stage 2 center shaft to NEMA 17 bottom (Z) | 52.81 mm | PASS |

---

## 6. Lifting Force, T8×2 Leadscrew Torque, and Motor Sizing Derivation

How hard does the leadscrew have to push sideways to lift the monitor, how much twisting torque does the NEMA 23 motor need, and why won't the monitor drop when you unplug the power? Every step below is derived from basic conservation of energy and high-school ramp physics.

### 6.1 Total Vertical Load Being Lifted

First, convert every kilogram lifted by the scissor mechanism into Newtons of downward weight (Weight = mass × 9.81 m/s²). Because the scissor arms' center of gravity moves only half as fast vertically as the top platform, only half of the arms' weight adds to the top load:

```text
27-inch monitor (generous 5.0 kg):            W_mon  = 5.0 × 9.81 = 49.05 N
Top platform + Lazy Susan + NEMA 17 + neck:   W_top  = 2.0 × 9.81 = 19.62 N
Scissor arms + steel shafts (50% effective):  W_arm  = 0.5 × 1.2 × 9.81 = 5.89 N
Nominal lifting load:                         W_nom  = 49.05 + 19.62 + 5.89 = 74.56 N  (7.60 kg)
Conservative design load (1.34× nominal):     W_des  = 100.0 N  (10.2 kg)
```

### 6.2 Where Does F = 2W ÷ tan(θ) Come From? (Conservation of Energy)

You do NOT need advanced statics to derive the scissor lifting force — it comes straight from Conservation of Energy (also called Virtual Work): ignoring friction, the mechanical work put IN by the screw pushing horizontally must equal the gravitational work gained OUT by lifting the monitor vertically:

```text
Work In (horizontal push) = Work Out (vertical lift)
F_ideal × (tiny horizontal move Δx) = W × (tiny vertical lift Δz)
Therefore:  F_ideal = W × (Δz ÷ Δx)
```

Now check how fast Z rises compared to how fast X moves when the angle increases by a tiny step (say 0.1°, from 17.8° to 17.9°):

```text
Tiny vertical rise:      Δz = 360 × (sin 17.9° - sin 17.8°) = 0.5981 mm
Tiny horizontal motion:  Δx = 180 × (cos 17.8° - cos 17.9°) = 0.0963 mm
Ratio (Mechanical Disadvantage): Δz ÷ Δx = 0.5981 ÷ 0.0963 = 6.211×
```

In exact calculus, the rate of change of sin(θ) is cos(θ), and the rate of change of cos(θ) is -sin(θ), so:

```text
dZ/dθ = 2 × L × cos(θ)    and    |dX/dθ| = L × sin(θ)
Δz ÷ Δx = (2 × L × cos θ) ÷ (L × sin θ) = 2 ÷ tan(θ)
F_ideal = 2 × W ÷ tan(θ)
```

Notice that L cancels out completely! Only the angle θ matters. At the lowest angle θ_LOW = 17.8° (tan 17.8° = 0.3211), 2 ÷ tan(17.8°) = 6.23× — meaning the carriage moves 1 mm left to lift the monitor 6.23 mm up, so it must push 6.23× harder than the monitor's weight! Adding a 25% allowance (× 1.25) for pin and linear-bearing friction:

```text
Nominal screw thrust force:  F_nom = (2 × 74.56 ÷ 0.3211) × 1.25 = 464.4 × 1.25 = 580.5 N
Design screw thrust force:   F_des = (2 × 100.0 ÷ 0.3211) × 1.25 = 622.9 × 1.25 = 778.7 N
```

### 6.3 Leadscrew Physics: Unwrapping a Screw Thread into a Flat Ramp

A screw thread is nothing more than a flat inclined ramp wrapped around a metal cylinder. Imagine unwrapping ONE full 360° turn of the T8×2 leadscrew (mean thread diameter d_m = 7.0 mm, lead l = 2.0 mm climbed per revolution):

- **Horizontal base of the ramp (1 full circumference around the screw):** Run = π × d_m = π × 7.0 = 21.99 mm
- **Vertical height climbed in 1 turn (the lead):** Rise = l = 2.0 mm
- **Ramp slope angle λ:** tan(λ) = Rise ÷ Run = 2.0 ÷ 21.99 = 0.0909  →  λ = arctan(0.0909) = 5.20°

Now imagine pushing a heavy crate (weight F) UP a ramp tilted at angle λ. Gravity tries to slide the crate downhill while friction resists motion. For a standard 30° trapezoidal thread (15° half-angle α), the angled V-groove wedges the nut slightly tighter, multiplying the friction coefficient μ = 0.15 (dry/PTFE brass on steel) by 1 ÷ cos(15°):

```text
Effective friction coefficient:  μ_eff = μ ÷ cos(15°) = 0.15 ÷ 0.9659 = 0.1553
Friction angle:                  φ_eff = arctan(0.1553) = 8.83°
```

Why does a T8×2 screw self-lock (never drop the monitor when power turns off), while a common 3D-printer T8×8 screw back-drives and drops the monitor? Think of placing a heavy book on a ramp: the book stays put as long as the ramp angle λ is shallower than the friction angle φ_eff (equivalently, μ_eff > tan λ):

```text
T8×2 (1-start, 2 mm lead):  tan(λ) = 0.0909  <  μ_eff = 0.1553   →  SELF-LOCKING = TRUE!
T8×8 (4-start, 8 mm lead):  tan(λ) = 0.3638  >  μ_eff = 0.1553   →  BACK-DRIVES (UNSAFE!)
```

Important lab note: Use dry PTFE lubricant (not heavy wet grease, which can drop μ near 0.09 and reduce self-locking margin), and add LOW/HIGH limit switches to your controller.

By balancing horizontal and vertical forces on the ramp, the sideways force needed at the thread radius to push load F up the ramp is F_tangential = F × tan(λ + φ_eff). Multiplying by the thread lever-arm radius r_m = d_m ÷ 2 = 3.5 mm (= 0.0035 m) gives the twisting torque needed from the motor, plus a tiny friction torque from the F8-16M ball thrust bearing (μ_tb = 0.004 at mean radius 6.0 mm = 0.006 m):

```text
Screw efficiency (ideal work ÷ real work):  η = tan(λ) ÷ tan(λ + φ_eff) = 0.0909 ÷ 0.2498 = 36.4%
Thread torque formula:                      T_thread = F × (d_m ÷ 2000) × tan(λ + φ_eff)
Thrust bearing friction torque:             T_tb     = F × 0.004 × 0.006
Nominal torque (74.6 N load):               T_nom    = 0.507 + 0.014 = 0.521 N·m
Design torque (100 N load):                 T_des    = 0.681 + 0.019 = 0.699 N·m
```

A standard compact 56 mm NEMA 23 stepper provides 1.26 N·m holding torque (~1.00 N·m dynamic torque at 200 RPM = 6.7 mm/s screw speed ≈ 20 mm/s lift speed). Safety factor = 1.00 ÷ 0.521 = 1.92× nominal (1.43× at 100 N design load; a 1.9 N·m NEMA 23 gives 2.88× nominal / 2.14× design).

### 6.4 Thrust Bearing and Linear Bearing Safety Factors

```text
F8-16M axial thrust bearing (static rating C0 = 3800 N):   SF = 3800 ÷ 778.7 = 4.88×
Dual LM8LUU linear bearings (C0 = 780 N each, e = 0 mm):   SF = (2 × 780) ÷ 100.0 = 15.6×
```

---

## 7. Scissor Arm Bending, Buckling, and Steel Pin Strength Derivation

Even if the motor is strong enough, we must prove the 3D-printed PETG-CF arms (12 mm thick × 30 mm wide, Bambu datasheet XY yield = 35 MPa) will not snap, bow sideways (buckle), or crush around the steel pins.

### 7.1 Breaking Down Forces on the Hardest-Working Arm

Assume a worst-case 60/40 side-to-side imbalance so ONE side of the scissor lift carries W_side = 0.60 × 100 N = 60.0 N at the shallowest angle θ_LOW = 17.8°. At the bottom sliding pin of that side, the pin pushes horizontally with F_h = 2 × W_side ÷ tan(17.8°) and vertically upward with F_v = W_side ÷ 2:

```text
Horizontal force on arm end:   F_h = 2 × 60.0 ÷ 0.3211 = 373.8 N
Vertical force on arm end:     F_v = 60.0 ÷ 2 = 30.0 N
```

Because the arm is tilted at angle θ = 17.8°, we split F_h and F_v into two directions relative to the arm itself: (1) ALONG the arm (squeezing it in compression, P_axial) and (2) PERPENDICULAR to the arm (trying to bend it like a seesaw around the middle pin, V_perp):

```text
Perpendicular bending force:  V_perp  = F_h × sin(θ) - F_v × cos(θ) = 1.5 × 60.0 × 0.95213 = 85.7 N
Axial squeezing force:        P_axial = F_h × cos(θ) + F_v × sin(θ) = 365.0 N
Bending moment at midpoint (L/2 = 90 mm):  M_center = V_perp × 90.0 = 7712 N·mm (7.71 N·m)
```

### 7.2 Beam Bending Stress at the Center Pin Hole (Where I and S Come From)

When a bar bends, the outer edges stretch or compress the most while the centerline stays unstressed. A beam's resistance to bending is called its Second Moment of Area (I). For a solid rectangle of thickness b and height h, I = b × h³ ÷ 12 (notice h is cubed — doubling a bar's height makes it 8× stiffer!).

Because there is a Ø8.20 mm pin hole right through the middle of the 30 mm tall arm, we subtract the missing material (d³) from I, and divide by the distance from the center to the outer edge (c = h ÷ 2 = 15.0 mm) to get the Section Modulus S = I ÷ c:

```text
Net moment of inertia:  I_net = b × (h³ - d³) ÷ 12 = 12 × (30³ - 8.20³) ÷ 12 = 26449 mm⁴
Net section modulus:    S_net = I_net ÷ (h ÷ 2)    = 26449 ÷ 15.0 = 1763.2 mm³
Net cross-section area: A_net = b × (h - d)        = 12 × (30 - 8.20) = 261.6 mm²
```

Bending stress equals Moment ÷ Section Modulus (σ_bend = M ÷ S), and direct compressive stress equals Force ÷ Area (σ_axial = P ÷ A). Around a round hole, internal force lines have to crowd past the edges like highway traffic merging around a pothole; engineers multiply the local stress at the hole rim by a Stress Concentration Factor (K_t_bend = 2.2, K_t_axial = 2.5):

```text
Nominal bending stress at outer edge:  σ_bend  = 7712 ÷ 1763.2 = 4.37 MPa
Direct compressive stress:             σ_axial = 365.0 ÷ 261.6 = 1.40 MPa
Outer-fiber peak stress:               σ_outer = 4.37 + 1.40 = 5.77 MPa
Hole-edge peak stress (with K_t):      σ_hole  = (8.20÷30)×4.37×2.2 + 1.40×2.5 = 6.12 MPa
Safety Factor vs. Bambu PETG-CF yield (35 MPa):     SF_yield = 35.0 ÷ 6.12 = 5.72×
Safety Factor vs. long-term creep limit (15 MPa):   SF_creep = 15.0 ÷ 5.77 = 2.60×
```

### 7.3 Out-of-Plane Buckling (Plastic Ruler Effect), Pin Bearing & Pin Shear

If you push on both ends of a thin ruler, it suddenly bows out sideways long before the material crushes. That sideways snap is called Euler Buckling, and its critical load is P_cr = π² × E × I_min ÷ L_eff², where E is the material's stiffness (modulus), I_min = 30 × 12³ ÷ 12 is the bending stiffness about the arm's thin 12 mm direction, and L_eff = 90 mm is the unsupported half-span between the end pin and the center cross-shaft:

```text
Weak-axis inertia:     I_min = 30 × 12³ ÷ 12 = 4320 mm⁴
Critical buckling load (conservative E = 2600 MPa):  P_cr = π² × 2600 × 4320 ÷ 90² = 13686 N  (SF = 37.5×)
Critical buckling load (PETG-CF E = 3500 MPa):       P_cr = π² × 3500 × 4320 ÷ 90² = 18423 N  (SF = 50.5×)
```

Finally, we check the total resultant force on the pin (by the Pythagorean theorem F_pin = √(F_h² + F_v²)), how hard the steel pin presses into the 12 mm printed arm hole (bearing pressure = Force ÷ projected rectangle d × t), how close the Ø8 mm hardened steel pin is to shearing in half (τ = Force ÷ circular area π d²/4), and the solid wall above the guide rail slot:

```text
Resultant pin force:             F_pin  = √(373.8² + 30.0²) = 375.0 N
Arm hole bearing pressure:       p_brg  = 375.0 ÷ (12.0 × 8.0) = 3.91 MPa  (SF = 9.0×)
Steel pin cross-section area:    A_pin  = π × 8.0² ÷ 4 = 50.27 mm²
Steel pin shear stress:          τ_1    = 375.0 ÷ 50.27 = 7.5 MPa single / 3.7 MPa double (steel yield 350 MPa → SF > 46×)
Guide rail solid top wall:       t_wall = 55.0 - (35.0 + 8.40 ÷ 2) = 15.80 mm  (vs 0.80 mm in RevE!)
```

---

## 8. Motorized Lazy Susan Stack-Up and Spur Gear Train Derivation

The Lazy Susan has to spin smoothly under motor control while holding a cantilevered 5 kg monitor without wobbling or grinding plastic against plastic.

### 8.1 Vertical Stack-Up & Why the Rotor Shaft Is 0.60 mm Shorter (Zero Wobble)

A thin single bearing rocks easily if a monitor pulls forward on it. We solve this by spacing TWO 6810-2RS bearings (Ø50 ID × Ø65 OD × 7 mm) apart by 6.0 mm solid shoulders, giving a center-to-center bearing span of 13.0 mm (lower center at Z_rel = -2.5 mm, upper center at Z_rel = +10.5 mm).

Crucial preload rule: The two bearing inner races plus the 6.0 mm inner spacer sleeve add up to 7.0 + 6.0 + 7.0 = 20.0 mm (from Z_rel = -6.0 to +14.0 mm). If the printed rotor shaft also ended at -6.0 mm, tightening the bottom keeper plate would clamp against the plastic shaft instead of squeezing the bearings tight! Even 0.20 mm of vertical play in the bearings gets magnified at the top of the screen by the lever ratio 371.5 ÷ 13.0 = 28.6× (0.20 × 28.6 = 5.7 mm of screen wobble!). By ending the rotor shaft at Z_rel = -5.4 mm (0.60 mm short of -6.0 mm), tightening the 4× M4×35 axial keeper bolts clamps the bearing stack solid with zero wobble.

| Lazy Susan Layer | Z_rel Range (mm) | Height (mm) | Diameters & Mechanical Purpose |
| --- | --- | --- | --- |
| Bottom Retainer Ring (12) | [-10.0, -6.0] | 4.0 | Ø85.0 OD × Ø58.5 ID; sits flush in Ø85.5 deck pocket; 6× M4×20 bolts |
| Axial Keeper Plate (16) | [-10.0, -6.0] | 4.0 | Ø56.5 OD × Ø22.0 ID; clamps lower inner race via 4× M4×35 + 1 mm washers |
| Lower 6810-2RS Bearing | [-6.0, +1.0] | 7.0 | Ø65 OD × Ø50 ID; recessed 6 mm in deck + 1 mm in stator to align axes |
| Stator Shoulder / Inner Spacer (14) | [+1.0, +7.0] | 6.0 | Positive shoulders separate outer races (Ø60 ID) & inner races (Ø55.5 OD) |
| Upper 6810-2RS Bearing | [+7.0, +14.0] | 7.0 | Bearing center-to-center span = 10.5 - (-2.5) = 13.0 mm |
| Non-Rubbing Air Gap | [+14.0, +15.0] | 1.0 | Guarantees zero plastic-on-plastic friction between stator & rotor |
| Geared Rotor Top Disc (15) | [+15.0, +24.5] | 9.5 | Ø104 OD; shaft stops at -5.4 (0.6 mm preload gap!); flush M5 nut pockets |
| Rotor 55T Gear Skirt (integral) | [+6.0, +18.0] | 12.0 face | Ø95.0 ID clears Ø85.0 stator by 5.0 mm radially; meshes w/ 15T pinion |

### 8.2 Stator Wall & Bolt Length Verification (Why Stator Is Ø85.0 mm)

A standard M4 hex nut pocket is 7.45 mm across flats (radial half-width = 3.725 mm when rotated so its flat sides face inward/outward). Around the Ø65.25 mm bearing bore (R = 32.625 mm), the stator outer diameter must be Ø85.0 mm (R = 42.50 mm) with bolts on Ø75.5 mm BCD (R = 37.75 mm):

```text
Inner solid wall to 6810-2RS bearing:  37.75 - 3.725 - 32.625 = 1.40 mm  (zero bearing clash!)
Outer solid wall to stator rim:        42.50 - (37.75 + 3.725) = 1.03 mm  (nut completely enclosed!)
M4×20 bolt tip height (from -10.0):    -10.0 + 20.0 = +10.0 mm  (engages 100% of nut at +6.2..+9.4; 5.0 mm below rotor!)
Neck M5×16 bolt tip (1.5 mm cbore):    +32.5 - 1.5 - 16.0 = +15.0 mm  (100% in rotor M5 nut; 0.0 mm protrusion below rotor!)
```

### 8.3 Overturning Moment and Bearing Force Couple

Holding a cantilevered monitor on two bearings 13 mm apart is like holding a broomstick horizontally with two hands 13 mm apart: the closer your hands are, the harder each hand must push in opposite directions (F = Moment ÷ Span). The monitor sits forward at Y_cg = 25 (neck front) + 10 (VESA plate) + 11 (half monitor thickness) = 46.0 mm. We also add a 20 N accidental hand push at the very top of the screen (h = 191.5 + 180.0 = 371.5 mm above the Lazy Susan):

```text
Static tipping moment:         M_static = 49.05 N × 0.046 m = 2.26 N·m
Peak moment (+20 N top push):  M_push   = 2.26 + 20.0 × 0.3715 = 9.69 N·m
6810-2RS radial bearing load:  F_rad    = M_push ÷ 0.013 m = 745 N   (rated C0 = 6600 N → SF = 8.9×)
Neck M5 bolt tension (lever = 2×43×sin 60° = 74.5 mm, 2 rear bolts): F_bolt = 9.69 ÷ (2×0.0745) = 65.0 N/bolt (SF > 90×)
```

### 8.4 Involute Spur Gear Math (15T Pinion : 55T Rotor)

Two meshing gears behave like two smooth rolling cylinders touching at their Pitch Circles. Tooth size is defined by the Module m = 2.0 mm (roughly how many millimeters of pitch diameter each tooth gets). From m = 2.0 mm, pressure angle PA = 20°, pinion teeth Z_1 = 15, and rotor teeth Z_2 = 55:

```text
Gear Ratio (torque multiplier):  i    = Z_2 ÷ Z_1 = 55 ÷ 15 = 3.667 : 1
Pinion Pitch Diameter:           d_p1 = m × Z_1 = 2.0 × 15 = 30.0 mm   (radius r_p1 = 15.0 mm)
Rotor Pitch Diameter:            d_p2 = m × Z_2 = 2.0 × 55 = 110.0 mm  (radius r_p2 = 55.0 mm)
Exact Center Distance:           CD   = r_p1 + r_p2 = m × (Z_1 + Z_2) ÷ 2 = 2.0 × 70 ÷ 2 = 70.0 mm
  → Inverted NEMA 17 axis sits at X = -70.0 mm, Y = 0.0 mm
```

Standard 20° involute gears add 1.0 × m above the pitch circle (addendum) and cut 1.25 × m below it (dedendum). For 0.6 mm nozzle 3D printing, we trim 0.12 mm off the tooth tips (tip relief so tips never clip roots) and add 0.20 mm backlash (tooth thinning so plastic swells don't bind):

```text
Pinion:  base r_b1 = 15 cos 20° = 14.10 mm | tip r_a1 = 15 + 2.0 - 0.12 = 16.88 mm (OD 33.76) | root r_f1 = 15 - 2.5 = 12.50 mm
Rotor:   base r_b2 = 55 cos 20° = 51.68 mm | tip r_a2 = 55 + 2.0 - 0.12 = 56.88 mm (OD 113.76) | root r_f2 = 55 - 2.5 = 52.50 mm
0.6 mm nozzle tip-width check:  15T tip = 1.24 mm (2.0 lines), 55T tip = 1.46 mm (2.4 lines) → use Arachne!
```

Gear torque and Lewis tooth bending stress (treating one gear tooth as a small cantilever beam of face width b = 11 mm, module m = 2.0 mm, and 15-tooth Lewis shape factor Y = 0.29 under a 0.45 N·m motor stall):

```text
Output pan torque (85% gear eff):   T_out = 0.25 × 3.667 × 0.85 = 0.78 N·m  vs. 0.19 N·m needed (SF = 4.1×)
Stall tooth tangential force:       F_t   = (0.45 × 3.667) ÷ (0.110 ÷ 2) = 30.0 N
Lewis tooth root bending stress:    σ_t   = F_t ÷ (b × m × Y) = 30.0 ÷ (11 × 2.0 × 0.29) = 4.70 MPa  (SF = 7.4×)
```

---

## 9. Monitor Neck Column, Tipping Stability, and Desk C-Clamp Derivations

### 9.1 Monitor Neck Hollow Box Column, Tie-Rods, and VESA 75/100 Access

The monitor neck is a hollow rectangular tube (48 mm wide × 46 mm deep outside, with a 22 × 20 mm hollow center → 13 mm side walls, 12 mm rear wall, 14 mm front wall) plus a 24 mm rear triangular gusset. Why hollow? Remember bending stiffness scales with height cubed (h³), so the center core contributes almost nothing to stiffness — removing it saves filament while keeping 96% of the bending strength!

```text
Hollow box moment of inertia:  I_neck = (48 × 46³ - 22 × 20³) ÷ 12 = 374677 mm⁴
Section modulus:               S_neck = I_neck ÷ (46 ÷ 2) = 16290 mm³
Peak bending stress (9.69 N·m): σ_neck = 9686 ÷ 16290 = 0.59 MPa   (printed ON SIDE → SF = 58.9×)
```

- **Internal Steel Tie-Rods:** The column height from Lazy Susan top (z_ls_top) to column top (z_vesa + 44.0) is 191.5 + 44.0 = 235.5 mm. Two Ø6.6 mm channels at X = ±17.5, Y = +2.0 mm have 6.5 mm deep flush bottom captive M6 hex pockets (so the 5.0 mm M6 nut sits 1.5 mm clear of the rotor) and open top seating for an M6 washer + nut. Cutting standard M6 threaded rod to 245 mm gives 100% nut engagement at both ends and protects against sudden impact.
- **VESA 75 × 75 and 100 × 100 Compatibility:** The 130 × 130 × 10 mm VESA plate bolts to the neck head via 4× M5×25 counterbored through-bolts on a 68 × 36 mm pattern (±34, ±18). All four corners of the neck head outside X = ±31 and Z = ±30.5 are notched wide open so both VESA 75 (±37.5) and VESA 100 (±50.0) M4 screw heads and screwdrivers clear cleanly.
- **Cable Management:** A 20 × 32 mm rounded exit window on the rear of the neck lets full-size AC power and HDMI/DP cables route cleanly outside with a slack loop (set a ±90° to ±120° software pan limit so cables never twist).

### 9.2 Free-Standing Base Tipping Stability (Center of Gravity Derivation)

A free-standing monitor stand tips forward the moment the monitor's forward push torque around the front edge of the base (Y_max = +128.0 mm) beats the stabilizing torque of the stand's own weight. First we compute the system Center of Gravity (Y_CG, Z_CG) as a mass-weighted average of all four subassemblies: Base + motor/rods = 2.4 kg (Y=-10, Z=30); Scissor = 1.2 kg (Y=0, Z=mid); Top + Lazy Susan = 1.4 kg (Y=-5); Monitor = 4.5 kg (Y=+46, Z=Z_VESA). Total mass M_tot = 9.5 kg:

```text
Y_CG = (2.4×(-10) + 1.2×0 + 1.4×(-5) + 4.5×46) ÷ 9.5 = +18.5 mm
Forward stability margin (distance from CG to front base edge):  margin = 128.0 - 18.5 = 109.5 mm
Tipping balance at top of screen:  F_tip × Z_screen_top = (M_tot × g) × margin
Therefore:  F_tip = (9.5 × 9.81) × (margin ÷ Z_screen_top)    and    Tilt_angle = arctan(margin ÷ Z_CG)
```

| Pose | Y_CG (mm) | Z_CG (mm) | Fwd Margin (mm) | Tilt Angle to Tip | Screen-Top Push to Tip |
| --- | --- | --- | --- | --- | --- |
| LOW (VESA 388.1 mm) | +18.5 | 228.6 | 109.5 | 25.6° | 18.0 N |
| HIGH (VESA 572.9 mm) | +18.5 | 355.0 | 109.5 | 17.1° | 13.6 N |

That is more than 2× more stable free-standing than the original RevE (7.5 N). Bolting on the two rear Desk C-Clamps locks the stand rigidly to the desk so it cannot tip under any push.

### 9.3 Desk C-Clamp Bracket, Thumb Knob, Swivel Pad & Clamping Range

Two heavy 34 mm wide C-clamp brackets (Part 20, printed flat on their side so continuous XY fibers wrap around the entire C-frame, with an R = 6.0 mm internal corner fillet to eliminate stress cracks) bolt to the rear baseplate via 4× M6×25 bolts (recessed inside 6.5 mm baseplate counterbores so screw heads sit 0.5 mm above the desk). A standard DIN 934 M10 hex nut drops into an 8.6 mm deep pocket on TOP of the 16 mm bottom jaw (leaving 7.4 mm of solid PETG-CF in pure compression).

How the exact desk thickness clamping range is derived using a standard hardware-store M10 × 70 mm hex bolt (head 6.4 mm tall, 70.0 mm threaded shank), the press-fit 15.0 mm Thumb Knob (Part 21), and the 10.0 mm Swivel Pressure Pad (Part 22, 5.5 mm deep tip pocket → 4.5 mm solid top above bolt tip):

```text
Raw jaw opening (desk top Z = 0 down to bottom jaw top Z = -58.0):  58.0 mm
Maximum desk thickness WITH 10.0 mm pressure pad:                   58.0 - 10.0 = 48.0 mm  (fits nearly all 18–45 mm desks!)
Minimum desk thickness (knob top touches jaw bottom at Z = -74.0):
  Knob extends (15.0 - 6.4) = 8.6 mm above bolt head → bolt head top at -74.0 - 8.6 = -82.6 mm
  70.0 mm bolt tip reaches Z = -82.6 + 70.0 = -12.6 mm
  Swivel pad top (+4.5 mm solid above tip) reaches Z = -12.6 + 4.5 = -8.1 mm  → clamps desks down to ~10 mm!
```

---

## 10. 0.6 mm PETG-CF Tolerances, Hex Nut Geometry, and Teardrop Bores

A 0.6 mm hardened nozzle extrudes slightly wider beads (~0.62 mm) and PETG-CF is stiff and unforgiving when hammered onto bearings or nuts. Every bore and nut pocket therefore includes exact engineered clearances.

### 10.1 Deriving Hex Nut Pocket Circumdiameter (d_c = AF ÷ cos 30°)

Standard metric hex nuts (DIN 934) are sized by their flat-to-flat wrench width, called Across Flats (AF). However, CAD programs draw hexagons using the point-to-point Circumdiameter (d_c). Splitting a regular hexagon into 6 equilateral triangles forms a 30°-60°-90° right triangle where the adjacent side is AF ÷ 2 and the hypotenuse is d_c ÷ 2:

```text
cos(30°) = Adjacent ÷ Hypotenuse = (AF ÷ 2) ÷ (d_c ÷ 2) = AF ÷ d_c
Solving for d_c:   d_c = AF_print ÷ cos(30°) = AF_print ÷ 0.866025
```

Why side-entry nut slots require exact 30° alignment: When a hex nut slides through a rectangular slot of width AF, its two parallel flat walls MUST ride against the slot walls, so its sharp corners point along the sliding direction! Rotating the hex pocket 30° the wrong way makes the flat back wall sit 0.077 × AF (~0.65 mm for M5) too shallow, stopping the nut before it reaches the bolt hole. Every slot in RevF v3 aligns flats strictly parallel to the chute and was verified in 3D by sliding real DIN 934 nut solids all the way to center (0.000 mm³ overlap).

| Metric Size | DIN 934 Nominal AF × H | Bolt Hole Ø | Pocket AF_print | Pocket Circum-Ø (d_c) | Pocket Height H_print |
| --- | --- | --- | --- | --- | --- |
| M3 | 5.5 × 2.4 mm | 3.50 mm | 5.95 mm | 6.87 mm | 2.90 mm |
| M4 | 7.0 × 3.2 mm | 4.50 mm | 7.45 mm | 8.60 mm | 3.70 mm |
| M5 | 8.0 × 4.0 mm | 5.50 mm | 8.45 mm | 9.76 mm | 4.60 mm |
| M6 | 10.0 × 5.0 mm | 6.60 mm | 10.50 mm | 12.12 mm | 5.60 mm |
| M10 | 17.0 × 8.0 mm | 10.60 mm | 17.50 mm | 20.21 mm | 8.60 mm |

### 10.2 Bearing, Rod, Pin, and Shaft Bore Clearances (+ 45° Teardrop Roofs)

Horizontal round holes printed without supports tend to droop slightly at their 12-o'clock top crown. Every horizontal linear-bearing, ball-bearing, and steel-rod bore in RevF v3 includes a truncated 45° teardrop crown pointing strictly upward (+Z on the build plate) — eliminating top droop with zero supports while keeping >85% circular contact.

| Feature | Hardware Nominal | CAD Printed Size | Clearance | Fit Type |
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

## 11. Complete Hardware BOM, 25 Pre-Oriented Print Parts, and File Map

### 11.1 Exact Verified Fastener & Off-the-Shelf Hardware BOM (100% Heat-Free)

Every bolt length below was verified in 3D as a solid DIN 912 socket-head cap screw (or DIN 933 hex bolt for M10) with DIN 934 hex nuts to confirm full thread engagement and zero protrusion into moving parts or the desk:

| Fastener / Hardware Item | Qty | Where Used & Verified Fit Check |
| --- | --- | --- |
| M3 × 20 mm SHCS + M3 hex nuts | 4 | T8×2 brass nut to Base Drive Carriage (nuts sit in rear Ø24 access bore) |
| M3 × 10 mm SHCS | 4 | Inverted NEMA 17 pan stepper to Top Platform Chassis (slotted holes) |
| M3 × 8 mm SHCS + M3 hex nut | 1 | Locks 15T Pan Pinion onto NEMA 17 D-shaft flat (drop-in hub slot) |
| M4 × 12 mm SHCS + M4 hex nuts | 6 | Linear rod & stub-pin clamp screws (Left Support, Right Block, Base Carriage) |
| M4 × 20 mm SHCS + M4 hex nuts | 6 | Lazy Susan Retainer Ring → Top Deck → Ø85 Stator (stops 5.0 mm below rotor!) |
| M4 × 25 mm SHCS + M4 hex nuts | 4 | Right Bearing End Cap → Right Thrust Block (clears carriage & collar) |
| M4 × 35 mm SHCS + M4 nuts + 1 mm washers | 4 | Lazy Susan Axial Keeper → Rotor shaft (clamps bearings via 0.6 mm draw gap!) |
| M4 × 12 mm SHCS (or monitor screws) | 4 | Monitor to VESA 75×75 or 100×100 plate (both patterns have open rear access) |
| M5 × 12–14 mm SHCS (+ washers) | 4 | NEMA 23 stepper motor to 8 mm Motor Mount faceplate (match motor hole depth) |
| M5 × 16 mm SHCS + M5 hex nuts | 14 | 8× Base Side Rails to Base Plate + 6× Monitor Neck to Geared Rotor (flush at rotor bot!) |
| M5 × 20 mm SHCS + M5 hex nuts | 12 | 4× Motor Mount, 2× Left Rod Support, 2× Right Thrust Block, 4× Inner Pivot Blocks |
| M5 × 25 mm SHCS + M5 hex nuts | 4 | VESA 75/100 Plate to Monitor Neck head (68 × 36 mm pattern, open rear nuts) |
| M6 × 25 mm SHCS + M6 hex nuts | 4 | Rear Desk C-Clamp Brackets to Base Plate (heads sit 0.5 mm recessed above desk) |
| M6 × 245 mm threaded rods + 4× M6 nuts/washers | 2 | Monitor Neck internal steel tie-rods (bottom M6 nuts flush inside 6.5 mm pockets) |
| M10 × 70 mm hex bolts (DIN 933) + M10 nuts | 2 | Desk C-Clamp tightening screws (bolt heads press into Thumb Knobs; nuts in jaws) |
| Ø8 mm hardened steel rods (cut lengths) | 16 | 2× 155 mm (base rails), 2× 157 mm (top rails), 4× 166 mm (cross-shafts), 8× 57 mm (pins) + 16× 8 mm E-clips |
| T8×2 leadscrew (166 mm) + flanged brass nut | 1 | Must be single-start T8×2 (2 mm lead, self-locking) + 2× M8 locking shaft collars + Ø19×25 coupler (6.35→8 mm) |
| Bearings & Steppers | — | 1× NEMA 23 (56 mm), 1× NEMA 17 (34 mm), 4× LM8LUU, 1× F8-16M, 1× 608-2RS, 2× 6810-2RS |

### 11.2 All 25 Pre-Oriented Print-Ready STEP Parts (Bambu Lab A1)

Every .step file in Sunflower_RevF_Print_Parts/ is already physically rotated onto its optimal build-plate face (Z = 0 is the bed, +Z is print UP) — drag and drop straight into Bambu Studio with NO manual rotation. 23 of 25 parts print with ZERO supports. Slicer baseline for 0.6 mm hardened nozzle + PETG-CF: Arachne wall generator (required for gears), 255–265°C nozzle, 75–80°C Textured PEI + thin glue stick, 10–30% cooling (0% first 3 layers), 4 walls, 35–45% gyroid infill, external spool holder (not AMS Lite), filament dried at 65°C for 6–8 hours.

| Part Name | Qty | Oriented Size X × Y × Z (mm) | Print Orientation | Supports |
| --- | --- | --- | --- | --- |
| 01_Base_Plate | 1× | 246.0 × 238.0 × 10.0 | Flat Cradle Up | None |
| 02_NEMA23_Motor_Mount | 1× | 62.0 × 76.0 × 58.0 | Upside Down Bridge On Bed | None |
| 03_Left_Rod_Support | 1× | 12.0 × 86.0 × 39.0 | Flat Upright | None |
| 04_Right_Thrust_Bearing_Block | 1× | 17.0 × 86.0 × 42.0 | Flat Upright | None |
| 05_Right_Bearing_End_Cap | 1× | 37.0 × 42.0 × 4.0 | Flat Face Down | None |
| 06_Base_Side_Rail_L | 1× | 242.0 × 45.0 × 27.5 | Flat Inner Wall Down | None |
| 06_Base_Side_Rail_R | 1× | 242.0 × 45.0 × 27.5 | Flat Inner Wall Down | None |
| 06b_Fixed_Pivot_Inner_Block | 2× | 32.0 × 45.0 × 12.0 | Flat Outer Wall Down | None |
| 07_Base_Drive_Carriage | 1× | 46.0 × 159.0 × 39.5 | Flat Upright | None |
| 08_Scissor_Arm_180mm | 8× | 210.0 × 30.0 × 12.0 | Flat On Side | None |
| 09_Spacer_Washer_1.5mm | 8× | 16.0 × 16.0 × 1.5 | Flat Ring Plain PETG Or Nylon | None |
| 09b_Alignment_Bushing_14.5mm | 6× | 14.0 × 14.0 × 14.5 | Upright End Down | None |
| 10_Top_Platform_Chassis | 1× | 246.0 × 196.0 × 40.0 | Upside Down Deck On Bed | None |
| 11_Top_Passive_Carriage | 1× | 46.0 × 104.0 × 26.0 | Upright | Tree Supports (buildplate) |
| 12_LS_Bottom_Retainer_Ring | 1× | 85.0 × 85.0 × 4.0 | Flat Ring | None |
| 13_LS_Stator_Housing | 1× | 85.0 × 85.0 × 14.0 | Flat Nut Pockets Up | None |
| 14_LS_Inner_Spacer_Sleeve | 1× | 55.5 × 55.5 × 6.0 | Flat Ring | None |
| 15_LS_Geared_Rotor_55T | 1× | 113.7 × 113.7 × 29.9 | Upside Down Disc On Bed | None |
| 16_LS_Axial_Keeper_Plate | 1× | 56.5 × 56.5 × 4.0 | Flat Ring | None |
| 17_Pan_Pinion_15T | 1× | 33.5 × 33.7 × 16.0 | Upside Down Gear On Bed | None |
| 18_Monitor_Neck_Column | 1× | 235.5 × 102.0 × 102.0 | On Side | Tree Supports (buildplate) |
| 19_VESA_75_100_Plate | 1× | 130.0 × 130.0 × 10.0 | Flat Counterbores Up | None |
| 20_Desk_C_Clamp_Bracket | 2× | 96.0 × 56.0 × 34.0 | Flat On Side | None |
| 21_Clamp_Thumb_Knob_M10 | 2× | 44.4 × 46.0 × 15.0 | Upside Down Hex Socket Up | None |
| 22_Clamp_Pressure_Pad_M10 | 2× | 32.0 × 32.0 × 10.0 | Upside Down Pocket Up | None |

### 11.3 Project Files Map

| File / Folder | Description |
| --- | --- |
| build_sunflower_revf.py | Parametric CadQuery CAD generator (RevF v3) — builds all 3 assemblies and all 25 oriented print STEP files |
| Sunflower_RevF_LOW.step | Complete 83-solid assembly at LOW pose (17.8°, VESA center = 388.1 mm) |
| Sunflower_RevF_HIGH.step | Complete 83-solid assembly at HIGH pose (55.0°, VESA center = 572.9 mm) |
| Sunflower_RevF_Assembly_LOW_HIGH.step | Side-by-side LOW + HIGH comparison assembly (166 solids) |
| Sunflower_RevF_Print_Parts/ | 25 individual pre-oriented .step parts + PRINT_ORIENTATION_GUIDE.md + PRINT_ORIENTATIONS_VISUAL_SHEET.png |
| Sunflower_RevF_Dimension_Calculations.docx | Google-Docs-ready engineering documentation (matches this README section-for-section) |
| README.md | Markdown version of the complete engineering documentation & dimension derivations |
| Sunflower_2Stage.step | Original untouched input reference file (legacy revision — do NOT print from this file) |
