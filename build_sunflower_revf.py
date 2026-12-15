"""
Sunflower RevF v5 — Parametric CAD Generator (100% Zero-Dremel / Zero-Cut / School-Lab Edition)
===============================================================================================
3D-Printable Motorized 2-Stage Coupled Scissor Lift + Motorized Lazy Susan Monitor Arm.

Engineered specifically for:
  - Bambu Lab A1 (256 x 256 x 256 mm) with 0.6 mm hardened steel nozzle & PETG-CF filament
    (all parts <= 246 x 242 mm for safe prime-line clearance; 0.6 mm PETG-CF bore/gear tolerances).
  - 100% HEAT-FREE, 100% ZERO-DREMEL, 100% ZERO-CUTTING ASSEMBLY!
    ZERO heat-set inserts, ZERO tapping, ZERO E-clip grooves, and ZERO cutting of hardened rods,
    leadscrews, or tie-rods — every single steel rod, bolt, and leadscrew drops in pre-cut off the shelf!
  - 5-Position Adjustable-Height VESA 75/100 Mount: 7 pairs of side-entry captive M5 nut slots along a
    narrow 60 mm neck spine allow mounting the VESA plate at -60, -40, -20, 0 (default), or +20 mm
    in 20 mm steps — fitting low-VESA, standard 27", and tall 32" monitors with full VESA 75/100 access!
  - Complete Desk C-Clamp hardware: C-Clamp Brackets (captive M10 nut pocket), ergonomic 6-lobe
    Hand Thumb Knobs (press-fit over M10x70 hex bolt head), and non-marring Swivel Pressure Pads!

Hardware (Aligned 1:1 with Verified Pre-Cut Purchased Parts — ZERO Cutting Required!):
  - Lift Drive : STEPPERONLINE 23HS22-2804S NEMA 23 (57x57x56 mm, 1.24 N*m, Ø6.35x21 mm shaft),
                 ZYLtech Ø20x25 mm plum jaw coupler (6.35->8 mm),
                 ZYLtech 200 mm Tr8x2 single-start leadscrew (2 mm lead, NO CUT — exits end-cap hole!) + Ø22 brass nut,
                 F8-16M thrust bearing + 608 radial bearing + Ø14x7 mm M8 locking shaft collar,
                 4x pre-cut MISUMI SFJ8-150 (Ø8x150 mm, HRC 58+ 52100 bearing steel) + 4x LM8LUU (45 mm) bearings.
  - Scissor    : True 2-stage coupled pantograph (L=180 mm, 12x30 mm arms),
                 4x DIN 931 M8x200 mm partial-thread hex bolts (172 mm smooth Ø8 shank!) + M8 Nyloc nuts,
                 8x DIN 931 M8x80 mm partial-thread hex bolts (58 mm smooth Ø8 shank!) + captive M8 Nyloc nuts.
  - Lazy Susan : Dual 6810-2RS thin-section bearings (50x65x7 mm) with positive spacer shoulders,
                 4x M4x35 full-length through-bolts prestressing the PETG-CF rotor shaft in compression,
                 1.0 mm non-rubbing air gap, inverted STEPPERONLINE 17HS15-1504S-X1 NEMA 17 (39 mm, 0.45 N*m,
                 Ø5x24 mm D-shaft) + m=2.0 involute spur gears (15T:55T, CD=70 mm).
  - Neck       : 2x pre-cut DIN 912 M6x200 mm Class 12.9 SHCS tie-bolts (recessed top bore -> flush bottom M6 nuts).
  - Ergonomics : Default VESA 75/100 center height (Pos 4) = 388.1 mm (LOW) to 572.9 mm (HIGH) -> 184.8 mm travel.
                 Adjustable VESA range across 5 positions: LOW 328.1..408.1 mm, HIGH 512.9..592.9 mm.

Outputs:
  - Sunflower_RevF_Assembly_LOW_HIGH.step  (Both LOW and HIGH assemblies side-by-side)
  - Sunflower_RevF_LOW.step                (Single LOW assembly centered at origin)
  - Sunflower_RevF_HIGH.step               (Single HIGH assembly centered at origin)
  - Sunflower_RevF_Print_Parts/*.step      (27 unique print-ready STEP parts pre-oriented for Bambu Lab A1)
"""

import os
import math
import cadquery as cq

# =============================================================================
# 1. MASTER ENGINEERING PARAMETERS (0.6 mm Hardened Nozzle + PETG-CF Tuned)
# =============================================================================
BASE_XMIN, BASE_XMAX = -123.0, 123.0   # 246.0 mm (10 mm inside 256 mm A1 bed!)
BASE_YMIN, BASE_YMAX = -114.0, 128.0   # 242.0 mm (14 mm inside 256 mm A1 bed — clear of prime line!)
BASE_T = 10.0                          # 10 mm plate (6 mm solid floor under recessed NEMA 23)

Z_BOT_PIVOT = 35.0                     # Co-planar drive axis: NEMA23 = T8 = rods = bot scissor pins
X_FIXED = -102.0                       # Fixed scissor pivot X (bottom, mid, top)
L_ARM = 180.0                          # Scissor arm center-to-center length
ARM_W = 30.0                           # Arm width (R = 15 mm ends)
ARM_T = 12.0                           # Arm thickness
PIN_D = 8.0                            # Hardened steel shaft diameter

# 0.6 mm PETG-CF precision clearances (no cracking stiff PETG-CF during assembly!)
BORE_PIVOT = 8.20                      # Tight running fit on Ø8.0 steel shaft (hand-ream w/ 8mm drill + PTFE lube)
BORE_ROD_FIX = 8.20                    # Snug fit on Ø8.0 linear rod (clamped by captive M4 screw)
SLOT_W = 8.40                          # Horizontal guide rail slot width for Ø8.0 pin
BORE_LM8LUU = 15.30                    # Hand-press fit for Ø15.0 LM8LUU (w/ 45 deg teardrop top relief!)
BORE_608 = 22.30                       # Hand-press fit for Ø22.0 608-2RS (w/ 45 deg teardrop top relief!)
BORE_F8_16M = 16.60                    # Clearance pocket for Ø16.0 F8-16M thrust bearing
BORE_6810_OD = 65.25                   # Hand-press fit for Ø65.0 6810-2RS outer race
SHAFT_6810_ID = 49.80                  # Smooth fit inside Ø50.0 6810-2RS inner race
BORE_NEMA17_SHAFT = 5.25               # Slip fit on Ø5.0 NEMA 17 D-shaft (locked by captive M3 nut!)

# Standard DIN 934 Captive Hex Nut dimensions (+0.45-0.50 mm 0.6 mm-nozzle drop-in clearance)
# circum_diameter = across_flats / cos(30 deg)
def hex_cd(af):
    return af / math.cos(math.radians(30.0))

M3_CLR, M3_AF, M3_H = 3.50,  5.95, 2.90
M4_CLR, M4_AF, M4_H = 4.50,  7.45, 3.70
M5_CLR, M5_AF, M5_H = 5.50,  8.45, 4.60
M6_CLR, M6_AF, M6_H = 6.60, 10.50, 5.60
M8_AF, M8_NYLOC_H   = 13.50, 8.40      # DIN 985 M8 Nyloc nut (13.0 AF x 7.8 H) w/ 0.6 mm PETG-CF clearance!
M10_CLR, M10_AF, M10_H = 10.60, 17.50, 8.60

THETA_LOW_DEG = 17.8                   # LOW angle -> VESA center = 388.05 mm
THETA_HIGH_DEG = 55.0                  # HIGH angle -> VESA center = 572.89 mm (184.84 mm travel)

# Y-plane symmetry layout (tuned for ZERO-CUTTING DIN 931 M8x80 & M8x200 smooth-shank bolt pivots!)
Y_ROD = 24.0                           # Pre-cut Ø8x150 mm hardened linear rods at Y = +/- 24.0 mm
Y_SLEEVE_OUT = 35.0                    # LM8LUU carriage sleeve outer face (3.35 mm wall around Ø15.30 bore)
Y_INNER_IN, Y_INNER_OUT = 39.0, 55.0   # Inner clevis ear / fixed block (16 mm thick -> houses captive M8 Nyloc!)
Y_CARRIAGE_OUT = Y_INNER_OUT           # 55.0 mm
Y_ARM_IN_MIN, Y_ARM_IN_MAX = 58.0, 70.0    # Inner scissor arm (12 mm; 100% on smooth Ø8 bolt shank!)
Y_WASH_MIN, Y_WASH_MAX = 70.0, 71.5        # 1.5 mm spacer washer (plain PETG/nylon!)
Y_ARM_OUT_MIN, Y_ARM_OUT_MAX = 71.5, 83.5  # Outer scissor arm (12 mm; 100% on smooth Ø8 bolt shank!)
Y_RAIL_IN, Y_RAIL_OUT = 85.5, 99.5         # Outer guide rail wall (14 mm thick)
Y_FLANGE_OUT = 113.0                       # Rail base mounting lug outer Y (M5 holes at Y = +/- 106.0)
BASE_RAIL_ZTOP = 51.5                      # 12.3 mm solid wall above slot; clears S1_Ctr M8 bolt head by 3.5 mm!

# Base X layout (fits within [-123, +123]; sized for pre-cut Ø8x150 mm rods & 200 mm Tr8x2!)
NEMA23_FACE_X = -67.0                  # Motor front mounting face
NEMA23_WALL_T = 8.0                    # Faceplate thickness -> X in [-67, -59]
NEMA23_LEN = 56.0                      # STEPPERONLINE 23HS22-2804S (1.24 N*m, flush inside base; open back fits 76mm!)
COUPLER_XMIN, COUPLER_XMAX = -56.0, -31.0  # Ø20 x 25 mm ZYLtech plum jaw coupler (6.35 -> 8 mm)
COUPLER_OD = 20.0
LEFT_ROD_XMIN, LEFT_ROD_XMAX = -42.0, -30.0
CARRIAGE_LEN = 46.0                    # Houses 45 mm LM8LUU + recessed Tr8x2 brass nut w/ rear captive M3 nuts
COLLAR_XMIN, COLLAR_XMAX = 95.0, 102.0 # Standard Ø14 x 7 mm M8 locking thrust collar (2.62 mm clear of carriage at LOW!)
COLLAR_OD = 14.0
RIGHT_BLK_XMIN, RIGHT_BLK_XMAX = 102.0, 119.0
END_CAP_XMIN, END_CAP_XMAX = 119.0, 123.0
BASE_ROD_X0, BASE_ROD_X1 = -38.5, 111.5    # Exact 150.0 mm pre-cut MISUMI SFJ8-150 linear rod!

# Top Platform & Lazy Susan Z-offsets relative to Z_TOP_PIVOT
TOP_LEFT_ROD_X = (-47.0, -39.5)        # Clears NEMA 17 (-48.85) by 1.85 mm & Ø85.5 retainer pocket (r=43.20 > 42.75)!
TOP_RIGHT_ROD_X = (99.0, 111.0)        # Clears Top Carriage LOW (92.38) by 6.62 mm; houses 150.0 mm pre-cut rod!
TOP_ROD_X0, TOP_ROD_X1 = -45.0, 105.0  # Exact 150.0 mm pre-cut MISUMI SFJ8-150 linear rod!
DECK_CLEAR = 17.0                      # 2.0 mm clearance above R=15 arm ends
DECK_T = 10.0                          # Deck Z relative to Z_top: [+17, +27]

# Lazy Susan Z relative to Z_deck_top (= Z_top + 27):
#   Bottom Retainer Ring : [-10.0, -6.0] (Ø85.0 OD, flush in Ø85.5 underside pocket!)
#   Lower 6810-2RS       : [ -6.0, +1.0] (6mm recessed into deck + 1mm into stator for precision alignment!)
#   Stator Spacer Rim    : [ +1.0, +7.0] (6mm positive shoulder separating outer races!)
#   Upper 6810-2RS       : [ +7.0, +14.0]
#   Non-rubbing Air Gap  : [+14.0, +15.0] (1.0 mm gap between stator top and rotor disc!)
#   Rotor Top Disc       : [+15.0, +24.5] (9.5 mm thick -> houses flush underside M5 captive hex pockets at R=43!)
#   Rotor Shaft Bottom   : [ -5.4, +14.5] (0.6 mm shorter than bearing stack -> zero-wobble axial clamping preload!)
#   Rotor 55T Gear Skirt : [ +6.0, +18.0] (12.0 mm face width, PCD=110, ID=95 clears Ø85 stator by 5.0 mm!)
#   Bottom Keeper Plate  : [-10.0, -6.0] (Ø56.5 OD, locked by 4x M4x35 through-bolts + washers up through rotor!)
LS_H_ABOVE_DECK = 24.5
LS_STATOR_OD = 85.0                    # R = 42.5 mm -> 9.88 mm thick wall around Ø65.25 bearing; 5.0 mm gap inside Ø95 skirt!
LS_STATOR_BCD_R = 37.75                # 6x M4x20 through-bolts on Ø75.5 mm BCD (tangential M4 hex pockets: zero bearing clash!)
LS_NECK_BCD_R = 43.0                   # 6x M5x16 bolts on Ø86 mm BCD (1.5 mm counterbored neck flange -> flush at rotor bottom!)

# Pan Spur Gear Train (m = 2.0 mm, 20 deg PA, 0.20 mm backlash for 0.6 mm PETG-CF)
GEAR_M = 2.0
GEAR_BACKLASH = 0.20
Z_PINION = 15
Z_ROTOR = 55
GEAR_CD = GEAR_M * (Z_PINION + Z_ROTOR) / 2.0  # 70.0 mm
NEMA17_X = -GEAR_CD                    # -70.0 mm, Y = 0.0 mm
NEMA17_W = 42.3
NEMA17_L = 39.0                        # STEPPERONLINE 17HS15-1504S-X1 (39 mm body, 0.45 N*m, Ø5x24 mm D-shaft!)
NEMA17_SHAFT_L = 24.0

# VESA & Adjustable-Height Monitor Neck (5 discrete height positions in 20 mm steps!)
NECK_COL_H_TOTAL = 244.0               # Total neck length from z_ls_top (fits 256 mm A1 bed w/ 12 mm margin!)
VESA_SLOT_ZS = (111.5, 131.5, 151.5, 171.5, 191.5, 211.5, 231.5)  # 7 pairs of side-entry M5 captive nut slots
VESA_MOUNT_X = 22.0                    # 44 x 40 mm M5 bolt quad (inside 60 mm spine -> 7.5 mm clear of VESA 75!)
VESA_MOUNT_DZ = 20.0
# 5 discrete VESA heights (Pos 1..5): 131.5, 151.5, 171.5, 191.5 (default), 211.5 mm above Lazy Susan top
NECK_TO_VESA_H = 191.5                 # Default Pos 4 (0 mm): LOW = 388.05 mm, HIGH = 572.89 mm
MONITOR_W = 610.0
MONITOR_H = 360.0
MONITOR_T = 22.0
MONITOR_BACK_Y = 35.0                  # Neck front at Y=25, VESA plate Y[25,35], Monitor Y[35,57]


# =============================================================================
# 2. GEOMETRY HELPERS (INVOLUTE SPUR GEARS + CAPTIVE HEX NUT POCKETS/SLOTS)
# =============================================================================
def make_spur_gear_wire(num_teeth, module=2.0, pressure_angle_deg=20.0,
                        backlash=0.20, profile_shift=0.0):
    alpha = math.radians(pressure_angle_deg)
    rp = 0.5 * module * num_teeth
    rb = rp * math.cos(alpha)
    ra = rp + module * (1.0 + profile_shift) - 0.12  # slight tip relief for 0.6 mm FDM
    rf = rp - module * (1.25 - profile_shift)

    pitch = math.pi * module
    tooth_arc_p = 0.5 * pitch - backlash
    half_tooth_ang_p = (tooth_arc_p / 2.0) / rp
    inv_alpha = math.tan(alpha) - alpha
    half_tooth_ang_b = half_tooth_ang_p + inv_alpha

    r_start = max(rb, rf)
    n_pts = 7
    flank_r = [r_start + (ra - r_start) * i / (n_pts - 1) for i in range(n_pts)]
    flank_angles = []
    for r in flank_r:
        phi = math.acos(min(1.0, rb / r)) if r > rb else 0.0
        inv_phi = math.tan(phi) - phi
        flank_angles.append((r, half_tooth_ang_b - inv_phi))

    pts = []
    step_ang = 2.0 * math.pi / num_teeth
    for k in range(num_teeth):
        base_ang = k * step_ang
        root_half = min(half_tooth_ang_b + (0.04 if rf < rb else 0.0), step_ang * 0.44)
        pts.append((rf * math.cos(base_ang - root_half), rf * math.sin(base_ang - root_half)))
        for r, ang in flank_angles:
            a = base_ang - ang
            pts.append((r * math.cos(a), r * math.sin(a)))
        for r, ang in reversed(flank_angles):
            a = base_ang + ang
            pts.append((r * math.cos(a), r * math.sin(a)))
        pts.append((rf * math.cos(base_ang + root_half), rf * math.sin(base_ang + root_half)))
    return pts


def build_spur_gear_solid(num_teeth, height, module=2.0, backlash=GEAR_BACKLASH,
                          inner_bore_d=None, phase_deg=0.0):
    pts = make_spur_gear_wire(num_teeth, module=module, backlash=backlash)
    wp = cq.Workplane("XY").polyline(pts).close().extrude(height)
    if inner_bore_d is not None and inner_bore_d > 0:
        wp = wp.faces(">Z").workplane().hole(inner_bore_d)
    if abs(phase_deg) > 1e-6:
        wp = wp.rotate((0, 0, 0), (0, 0, 1), phase_deg)
    return wp


def make_side_nut_slot_y(cx, cy, z_bot, af, slot_h, exit_y):
    """
    Create a horizontal drop-in captive hex nut slot centered at (cx, cy), Z in [z_bot, z_bot+slot_h],
    sliding open along Y from `cy` out to `exit_y` (nut flats parallel to Y, vertices pointing along +/-Y!).
    """
    hex_part = (
        cq.Workplane("XY", origin=(cx, cy, z_bot))
        .polygon(6, hex_cd(af))
        .extrude(slot_h)
        .rotate((cx, cy, z_bot), (cx, cy, z_bot + 1.0), 30.0)
    )
    y_min = min(cy, exit_y)
    y_len = abs(exit_y - cy)
    chute = (
        cq.Workplane("XY", origin=(0, 0, z_bot))
        .moveTo(cx - af / 2.0, y_min)
        .rect(af, y_len, centered=False)
        .extrude(slot_h)
    )
    return hex_part.union(chute)


def make_side_nut_slot_x(cx, cy, z_bot, af, slot_h, exit_x):
    """
    Horizontal drop-in captive hex nut slot centered at (cx, cy), sliding open along X to `exit_x`
    (polygon(6) naturally has flats parallel to X and vertices pointing along +/-X!).
    """
    hex_part = (
        cq.Workplane("XY", origin=(cx, cy, z_bot))
        .polygon(6, hex_cd(af))
        .extrude(slot_h)
    )
    x_min = min(cx, exit_x)
    x_len = abs(exit_x - cx)
    chute = (
        cq.Workplane("XY", origin=(0, 0, z_bot))
        .moveTo(x_min, cy - af / 2.0)
        .rect(x_len, af, centered=False)
        .extrude(slot_h)
    )
    return hex_part.union(chute)


def make_drop_nut_slot_xz(cx, y_max, cz, af, slot_h, exit_z):
    """
    Vertical drop-in captive hex nut slot in XZ plane spanning Y in [y_max - slot_h, y_max],
    opening along +/-Z to `exit_z` (nut flats vertical/parallel to Z, vertices pointing along +/-Z!).
    """
    hex_part = (
        cq.Workplane("XZ", origin=(0, y_max, 0))
        .center(cx, cz)
        .polygon(6, hex_cd(af))
        .extrude(slot_h)
        .rotate((cx, 0, cz), (cx, 1, cz), 30.0)
    )
    z_min = min(cz, exit_z)
    z_len = abs(exit_z - cz)
    chute = (
        cq.Workplane("XZ", origin=(0, y_max, 0))
        .moveTo(cx - af / 2.0, z_min)
        .rect(af, z_len, centered=False)
        .extrude(slot_h)
    )
    return hex_part.union(chute)


def make_teardrop_bore_yz(x0, length, cy, cz, diam, crown_add=1.0, up_sign=1.0):
    """
    Horizontal circular bore along +X (in YZ plane) with a truncated 45-deg teardrop crown
    pointing in `up_sign * +Z` (the print UP direction) to eliminate 0.6 mm PETG-CF roof sag!
    """
    r = diam / 2.0
    max_add = r * (math.sqrt(2.0) - 1.0) - 0.10
    add = min(crown_add, max(0.25, max_add))
    s = r * math.sqrt(0.5)
    y_half = r * math.sqrt(2.0) - (r + add)
    cyl = cq.Workplane("YZ", origin=(x0, 0, 0)).center(cy, cz).circle(r).extrude(length)
    crown = (
        cq.Workplane("YZ", origin=(x0, 0, 0))
        .polyline([
            (cy - s, cz + up_sign * s),
            (cy - y_half, cz + up_sign * (r + add)),
            (cy + y_half, cz + up_sign * (r + add)),
            (cy + s, cz + up_sign * s),
            (cy, cz),
        ])
        .close()
        .extrude(length)
    )
    return cyl.union(crown)


def make_teardrop_bore_xz(y_max, length, cx, cz, diam, crown_add=0.6, up_sign=1.0):
    """Horizontal circular bore along -Y (in XZ plane) with truncated 45-deg teardrop top relief."""
    r = diam / 2.0
    max_add = r * (math.sqrt(2.0) - 1.0) - 0.10
    add = min(crown_add, max(0.25, max_add))
    s = r * math.sqrt(0.5)
    x_half = r * math.sqrt(2.0) - (r + add)
    cyl = cq.Workplane("XZ", origin=(0, y_max, 0)).center(cx, cz).circle(r).extrude(length)
    crown = (
        cq.Workplane("XZ", origin=(0, y_max, 0))
        .polyline([
            (cx - s, cz + up_sign * s),
            (cx - x_half, cz + up_sign * (r + add)),
            (cx + x_half, cz + up_sign * (r + add)),
            (cx + s, cz + up_sign * s),
            (cx, cz),
        ])
        .close()
        .extrude(length)
    )
    return cyl.union(crown)


# =============================================================================
# 3. INDIVIDUAL 3D-PRINTABLE PART BUILDERS (100% HEAT-FREE CAPTIVE HEX NUTS!)
# =============================================================================

def build_base_plate():
    """01_Base_Plate: 246 x 238 x 10 mm (A1 prime-line safe!), flush counterbored M5 (5.5 mm) / M6 (6.5 mm) holes."""
    dx = BASE_XMAX - BASE_XMIN
    dy = BASE_YMAX - BASE_YMIN
    cx = 0.5 * (BASE_XMIN + BASE_XMAX)
    cy = 0.5 * (BASE_YMIN + BASE_YMAX)

    plate = (
        cq.Workplane("XY")
        .center(cx, cy)
        .rect(dx, dy)
        .extrude(BASE_T)
        .edges("|Z").fillet(10.0)
    )
    # 4 mm recessed NEMA 23 cradle (Z = 6..10)
    cradle = (
        cq.Workplane("XY", origin=(0, 0, 6.0))
        .moveTo(BASE_XMIN - 1.0, -29.8)
        .rect(NEMA23_FACE_X - BASE_XMIN + 1.5, 59.6, centered=False)
        .extrude(5.0)
    )
    plate = plate.cut(cradle)

    # Exact world-coordinate M5 through-holes + underside counterbores (Z=0..5.5, Ø10.0 -> DIN 912 M5 head 5.0 mm sits recessed!)
    m5_pts = [
        (-112.0, -33.5), (-112.0, 33.5), (-63.0, -33.5), (-63.0, 33.5),
        (-36.0, -37.5), (-36.0, 37.5),
        (110.5, -37.5), (110.5, 37.5),
        (-110.0, -106.0), (-36.0, -106.0), (36.0, -106.0), (110.0, -106.0),
        (-110.0,  106.0), (-36.0,  106.0), (36.0,  106.0), (110.0,  106.0),
        (-113.0, -47.0), (-91.0, -47.0),
        (-113.0,  47.0), (-91.0,  47.0),
    ]
    m5_thru = cq.Workplane("XY", origin=(0, 0, -1.0)).pushPoints(m5_pts).circle(M5_CLR / 2.0).extrude(BASE_T + 2.0)
    m5_cb   = cq.Workplane("XY", origin=(0, 0, -0.5)).pushPoints(m5_pts).circle(10.0 / 2.0).extrude(6.0)
    plate = plate.cut(m5_thru).cut(m5_cb)

    # Rear M6 Desk C-Clamp bolts (+/-82, +/-62 at Y=-106.5) + Front optional anchor bolts (+/-95, Y=+118)
    # 6.5 mm deep counterbore (Z=0..6.5, Ø11.6 -> DIN 912 M6 head 6.0 mm sits 0.5 mm recessed above desk!)
    m6_pts = [
        (-82.0, -106.5), (-62.0, -106.5),
        ( 62.0, -106.5), ( 82.0, -106.5),
        (-95.0,  118.0), ( 95.0,  118.0),
    ]
    m6_thru = cq.Workplane("XY", origin=(0, 0, -1.0)).pushPoints(m6_pts).circle(M6_CLR / 2.0).extrude(BASE_T + 2.0)
    m6_cb   = cq.Workplane("XY", origin=(0, 0, -0.5)).pushPoints(m6_pts).circle(11.6 / 2.0).extrude(7.0)
    plate = plate.cut(m6_thru).cut(m6_cb)
    return plate


def build_nema23_mount():
    """02_NEMA23_Motor_Mount: 8 mm faceplate (47.14 mm M5 pattern + Ø38.6 pilot), 4x side-entry captive M5 nut slots."""
    fp = (
        cq.Workplane("XY", origin=(0, 0, 10.0))
        .moveTo(NEMA23_FACE_X, -38.0)
        .rect(NEMA23_WALL_T, 76.0, centered=False)
        .extrude(56.0)
    )
    wall_l = (
        cq.Workplane("XY", origin=(0, 0, 10.0))
        .moveTo(-121.0, -38.0)
        .rect(NEMA23_FACE_X - (-121.0) + NEMA23_WALL_T, 8.5, centered=False)
        .extrude(56.0)
    )
    wall_r = (
        cq.Workplane("XY", origin=(0, 0, 10.0))
        .moveTo(-121.0, 29.5)
        .rect(NEMA23_FACE_X - (-121.0) + NEMA23_WALL_T, 8.5, centered=False)
        .extrude(56.0)
    )
    top_bridge = (
        cq.Workplane("XY", origin=(0, 0, 64.0))
        .moveTo(-121.0, -38.0)
        .rect(NEMA23_FACE_X - (-121.0) + NEMA23_WALL_T, 76.0, centered=False)
        .extrude(4.0)
    )
    mount = fp.union(wall_l).union(wall_r).union(top_bridge)

    pilot = (
        cq.Workplane("YZ", origin=(NEMA23_FACE_X - 0.5, 0, 0))
        .center(0, Z_BOT_PIVOT)
        .circle(38.6 / 2.0)
        .extrude(3.5)
    )
    shaft_bore = (
        cq.Workplane("YZ", origin=(NEMA23_FACE_X - 1.0, 0, 0))
        .center(0, Z_BOT_PIVOT)
        .circle(24.0 / 2.0)
        .extrude(NEMA23_WALL_T + 2.0)
    )
    mount = mount.cut(pilot).cut(shaft_bore)

    # 4x NEMA 23 M5 clearance holes on exact 47.14 x 47.14 mm square
    hp = 47.14 / 2.0
    for sy in (-1, 1):
        for sz in (-1, 1):
            bh = (
                cq.Workplane("YZ", origin=(NEMA23_FACE_X - 1.0, 0, 0))
                .center(sy * hp, Z_BOT_PIVOT + sz * hp)
                .circle(5.6 / 2.0)
                .extrude(NEMA23_WALL_T + 2.0)
            )
            mount = mount.cut(bh)

    # 4x HEAT-FREE M5 base mounting holes + side-entry captive M5 hex nut slots (Z=18..22.6, open to Y=+/-39!)
    for (x, y) in [(-112.0, -33.5), (-112.0, 33.5), (-63.0, -33.5), (-63.0, 33.5)]:
        h = cq.Workplane("XY", origin=(x, y, 9.5)).circle(M5_CLR / 2.0).extrude(18.5)
        slot = make_side_nut_slot_y(x, y, 18.0, M5_AF, M5_H, 39.5 if y > 0 else -39.5)
        mount = mount.cut(h).cut(slot)

    # 3.5 mm deep teardrop tip-clearance pockets on outer side walls (Y=+/-34.5..38.5) for BotFix M8x80 bolt tips (Y=+/-36.1)
    # Motor mount prints UPSIDE DOWN -> teardrop crown points toward -Z (up_sign=-1.0)! Leaves 5.0 mm solid wall to motor!
    for sy in (-1, 1):
        y_max_p = 38.5 if sy > 0 else -34.5
        tip_clr = make_teardrop_bore_xz(y_max_p, 4.0, X_FIXED, Z_BOT_PIVOT, 10.6, crown_add=0.7, up_sign=-1.0)
        mount = mount.cut(tip_clr)

    return mount


def build_left_rod_support():
    """03_Left_Rod_Support: Straddles Ø20 plum coupler; houses pre-cut Ø8x150 mm rods at Y=+/-24 mm."""
    dx = LEFT_ROD_XMAX - LEFT_ROD_XMIN
    blk_l = cq.Workplane("XY", origin=(0, 0, 10.0)).moveTo(LEFT_ROD_XMIN, -43.0).rect(dx, 30.0, centered=False).extrude(39.0)
    blk_r = cq.Workplane("XY", origin=(0, 0, 10.0)).moveTo(LEFT_ROD_XMIN,  13.0).rect(dx, 30.0, centered=False).extrude(39.0)
    bridge = cq.Workplane("XY", origin=(0, 0, 10.0)).moveTo(LEFT_ROD_XMIN, -14.0).rect(dx, 28.0, centered=False).extrude(8.0)
    part = blk_l.union(blk_r).union(bridge)

    xc = 0.5 * (LEFT_ROD_XMIN + LEFT_ROD_XMAX)
    for sy in (-1, 1):
        # Blind bore from X = -39.0 out through -30.0 (rod seats cleanly at X = -38.5 -> 8.5 mm engagement!)
        rod_h = make_teardrop_bore_yz(BASE_ROD_X0 - 0.5, LEFT_ROD_XMAX - (BASE_ROD_X0 - 0.5) + 1.0, sy * Y_ROD, Z_BOT_PIVOT, BORE_ROD_FIX, crown_add=0.6, up_sign=1.0)
        # Top M4 clearance hole + side-entry captive M4 hex nut slot (Z=41.5..45.2, open to -X!)
        set_h = cq.Workplane("XY", origin=(xc, sy * Y_ROD, Z_BOT_PIVOT)).circle(M4_CLR / 2.0).extrude(16.0)
        set_slot = make_side_nut_slot_x(xc, sy * Y_ROD, 41.5, M4_AF, M4_H, LEFT_ROD_XMIN - 1.5)
        part = part.cut(rod_h).cut(set_h).cut(set_slot)

    # 2x M5 base holes + side-entry captive M5 nut slots (open to Y=+/-44!)
    for sy in (-1, 1):
        mh = cq.Workplane("XY", origin=(-36.0, sy * 37.5, 9.5)).circle(M5_CLR / 2.0).extrude(18.5)
        mslot = make_side_nut_slot_y(-36.0, sy * 37.5, 18.0, M5_AF, M5_H, sy * 44.5)
        part = part.cut(mh).cut(mslot)

    return part


def build_right_thrust_block():
    """
    04_Right_Thrust_Bearing_Block: F8-16M thrust bearing + 5mm thrust wall + 608-2RS radial bearing.
    100% HEAT-FREE + 45-deg teardrop horizontal bearing pockets (zero roof sag on 0.6 mm PETG-CF!):
      - 2x M5 base holes w/ side-entry captive M5 nut slots (Y=+/-44)
      - 4x M4x25 End Cap through-bolts w/ flush captive M4 hex pockets on -X face (X=102..105.7)
      - 2x M4 rod clamp holes w/ side-entry captive M4 nut slots (open to +X, outside End Cap!)
    """
    dx = RIGHT_BLK_XMAX - RIGHT_BLK_XMIN  # 17 mm (X in [102, 119])
    part = (
        cq.Workplane("XY", origin=(0, 0, 10.0))
        .moveTo(RIGHT_BLK_XMIN, -43.0)
        .rect(dx, 86.0, centered=False)
        .extrude(42.0)  # Z in [10, 52]
    )

    bore_thru = make_teardrop_bore_yz(RIGHT_BLK_XMIN - 1.0, dx + 2.0, 0, Z_BOT_PIVOT, 10.6, crown_add=0.7, up_sign=1.0)
    # F8-16M pocket on -X face: X in [102.0, 107.0]
    p_thrust = make_teardrop_bore_yz(RIGHT_BLK_XMIN - 0.5, 5.5, 0, Z_BOT_PIVOT, BORE_F8_16M, crown_add=1.0, up_sign=1.0)
    # 608-2RS pocket on +X face: X in [112.0, 119.0] (leaves 5.0 mm solid thrust wall [107..112]!)
    p_608 = make_teardrop_bore_yz(112.0, 8.0, 0, Z_BOT_PIVOT, BORE_608, crown_add=1.2, up_sign=1.0)
    part = part.cut(bore_thru).cut(p_thrust).cut(p_608)

    # Dual 8 mm rod bores from -X face (10.0 mm deep -> seats pre-cut 150.0 mm rod at X=+111.5!) + M4 clamp nut slots
    for sy in (-1, 1):
        rod_h = make_teardrop_bore_yz(RIGHT_BLK_XMIN - 0.5, (BASE_ROD_X1 + 0.5) - (RIGHT_BLK_XMIN - 0.5), sy * Y_ROD, Z_BOT_PIVOT, BORE_ROD_FIX, crown_add=0.6, up_sign=1.0)
        set_h = cq.Workplane("XY", origin=(RIGHT_BLK_XMIN + 6.5, sy * Y_ROD, Z_BOT_PIVOT)).circle(M4_CLR / 2.0).extrude(18.0)
        set_slot = make_side_nut_slot_x(RIGHT_BLK_XMIN + 6.5, sy * Y_ROD, 42.0, M4_AF, M4_H, RIGHT_BLK_XMAX + 1.5)
        part = part.cut(rod_h).cut(set_h).cut(set_slot)

    # 4x M4x25 End-Cap THROUGH-BOLTS (X=102..119) + flush captive M4 hex pockets on -X face (X=102..105.7)
    for sy in (-1, 1):
        for zc in (21.5, 46.5):
            ch = (
                cq.Workplane("YZ", origin=(RIGHT_BLK_XMIN - 1.0, 0, 0))
                .center(sy * 15.0, zc)
                .circle(M4_CLR / 2.0)
                .extrude(dx + 2.0)
            )
            npk = (
                cq.Workplane("YZ", origin=(RIGHT_BLK_XMIN - 0.5, 0, 0))
                .center(sy * 15.0, zc)
                .polygon(6, hex_cd(M4_AF))
                .extrude(M4_H + 0.5)
            )
            part = part.cut(ch).cut(npk)

    # 2x M5 base holes at X=110.5, Y=+/-37.5 + side-entry captive M5 nut slots
    for sy in (-1, 1):
        mh = cq.Workplane("XY", origin=(110.5, sy * 37.5, 9.5)).circle(M5_CLR / 2.0).extrude(18.5)
        mslot = make_side_nut_slot_y(110.5, sy * 37.5, 18.0, M5_AF, M5_H, sy * 44.5)
        part = part.cut(mh).cut(mslot)

    return part


def build_right_end_cap():
    """05_Right_Bearing_End_Cap: Retains 608-2RS outer race on +X side (4x M4x25 through-bolts)."""
    dx = END_CAP_XMAX - END_CAP_XMIN  # 4.0 mm (X in [119, 123])
    cap = (
        cq.Workplane("XY", origin=(0, 0, 15.0))
        .moveTo(END_CAP_XMIN, -21.0)
        .rect(dx, 42.0, centered=False)
        .extrude(37.0)
    )
    center_h = (
        cq.Workplane("YZ", origin=(END_CAP_XMIN - 1.0, 0, 0))
        .center(0, Z_BOT_PIVOT)
        .circle(14.5 / 2.0)
        .extrude(dx + 2.0)
    )
    cap = cap.cut(center_h)
    for sy in (-1, 1):
        for zc in (21.5, 46.5):
            ch = (
                cq.Workplane("YZ", origin=(END_CAP_XMIN - 1.0, 0, 0))
                .center(sy * 15.0, zc)
                .circle(M4_CLR / 2.0)
                .extrude(dx + 2.0)
            )
            cap = cap.cut(ch)
    return cap


def build_base_side_rail(side=1):
    """06_Base_Side_Rail_L/R: Heavy 14mm wall w/ closed Ø8.2 pivot bore, 8.4mm guide slot, top-drop M5 hex nut pockets."""
    y0 = Y_RAIL_IN if side > 0 else -Y_RAIL_OUT
    wall = (
        cq.Workplane("XY", origin=(0, 0, 10.0))
        .moveTo(-121.0, y0)
        .rect(242.0, Y_RAIL_OUT - Y_RAIL_IN, centered=False)
        .extrude(BASE_RAIL_ZTOP - 10.0)  # Z in [10, 51.5] -> 12.3 mm top wall; 3.5 mm clear under S1_Ctr M8 bolt head!
    )

    lug_y0 = Y_RAIL_OUT if side > 0 else -Y_FLANGE_OUT
    for lx in (-110.0, -36.0, 36.0, 110.0):
        lug = (
            cq.Workplane("XY", origin=(0, 0, 10.0))
            .moveTo(lx - 7.5, lug_y0)
            .rect(15.0, Y_FLANGE_OUT - Y_RAIL_OUT, centered=False)
            .extrude(10.0)  # 10 mm thick lug -> 5.4 mm solid floor below M5 hex nut!
        )
        wall = wall.union(lug)
        mh = cq.Workplane("XY", origin=(lx, side * 106.0, 9.0)).circle(M5_CLR / 2.0).extrude(12.0)
        # Drop-in M5 captive hex nut pocket recessed into TOP of lug (Z=15.4..20.5)
        npk = (
            cq.Workplane("XY", origin=(lx, side * 106.0, 15.4))
            .polygon(6, hex_cd(M5_AF))
            .extrude(5.5)
        )
        wall = wall.cut(mh).cut(npk)

    y_cut_max = (Y_RAIL_OUT + 1.0) if side > 0 else (-Y_RAIL_IN + 1.0)
    fix_h = (
        cq.Workplane("XZ", origin=(0, y_cut_max, 0))
        .center(X_FIXED, Z_BOT_PIVOT)
        .circle(BORE_PIVOT / 2.0)
        .extrude(Y_RAIL_OUT - Y_RAIL_IN + 2.0)
    )
    slot = (
        cq.Workplane("XZ", origin=(0, y_cut_max, 0))
        .center(36.0, Z_BOT_PIVOT)
        .slot2D(72.0 + SLOT_W, SLOT_W, 0.0)
        .extrude(Y_RAIL_OUT - Y_RAIL_IN + 2.0)
    )
    wall = wall.cut(fix_h).cut(slot)
    return wall


def build_fixed_pivot_inner_block(side=1):
    """06b_Fixed_Pivot_Inner_Block: Double-shear inner clevis w/ top-drop captive M8 Nyloc slot + side M5 base nut slots."""
    y0 = Y_INNER_IN if side > 0 else -Y_INNER_OUT
    blk = (
        cq.Workplane("XY", origin=(0, 0, 10.0))
        .moveTo(-120.0, y0)
        .rect(36.0, Y_INNER_OUT - Y_INNER_IN, centered=False)
        .extrude(BASE_RAIL_ZTOP - 10.0)  # Z in [10, 51.5]
    )
    y_cut_max = (Y_INNER_OUT + 1.0) if side > 0 else (-Y_INNER_IN + 1.0)
    pin_h = (
        cq.Workplane("XZ", origin=(0, y_cut_max, 0))
        .center(X_FIXED, Z_BOT_PIVOT)
        .circle(BORE_PIVOT / 2.0)
        .extrude(Y_INNER_OUT - Y_INNER_IN + 2.0)
    )
    # Top-drop captive DIN 985 M8 Nyloc nut slot (Y in +/- [39.2, 47.6], opens straight UP!)
    y_n_max = 47.6 if side > 0 else -39.2
    m8_slot = make_drop_nut_slot_xz(X_FIXED, y_n_max, Z_BOT_PIVOT, M8_AF, M8_NYLOC_H, BASE_RAIL_ZTOP + 2.0)
    blk = blk.cut(pin_h).cut(m8_slot)
    for lx in (-113.0, -91.0):
        mh = cq.Workplane("XY", origin=(lx, side * 47.0, 9.5)).circle(M5_CLR / 2.0).extrude(18.5)
        # Side-entry M5 captive nut slot opening toward inner face (Y = +/- 38.0)
        mslot = make_side_nut_slot_y(lx, side * 47.0, 18.0, M5_AF, M5_H, side * 38.0)
        blk = blk.cut(mh).cut(mslot)
    return blk


def build_base_drive_carriage(x_pos):
    """
    07_Base_Drive_Carriage: 100% CO-PLANAR at Z = 35 mm, ZERO-CUTTING M8x80 BOLT DOUBLE-SHEAR CLEVIS YOKE!
      - Dual Ø15.30 LM8LUU bores at Y=+/-24 mm w/ 45-deg teardrop roof relief (3.35 mm outer wall, 4.35 mm inner web!)
      - Recessed Tr8x2 flanged brass nut bolted w/ 4x M3x20 through-bolts into captive M3 hex pockets
      - True double-shear U-clevis yoke straddling Arm_S1_Inner (Y in +/- [58, 70]) on BOTH sides:
        inner ears Y=+/-[39, 55] (w/ top-drop captive M8 Nyloc nut slots!) + outer ears Y=+/-[72, 83.5]
        joined by 6.0 mm bottom yoke bridge (Z=12.5..18.5) -> zero-support upright print!
    """
    x0 = x_pos - CARRIAGE_LEN / 2.0
    center_blk = (
        cq.Workplane("XY", origin=(0, 0, 12.5))
        .moveTo(x0, -Y_SLEEVE_OUT)
        .rect(CARRIAGE_LEN, 2.0 * Y_SLEEVE_OUT, centered=False)
        .extrude(39.5)  # Z in [12.5, 52.0], Y in [-35, +35]
    )
    # 6.0 mm solid bottom yoke bridge under Arm_S1_Inner & M8 bolt tip (arm bottom R=15 at Z=20.0 -> 1.5 mm air gap!)
    yoke_bridge = (
        cq.Workplane("XY", origin=(0, 0, 12.5))
        .moveTo(x_pos - 14.0, -Y_ARM_OUT_MAX)
        .rect(28.0, 2.0 * Y_ARM_OUT_MAX, centered=False)
        .extrude(6.0)  # Z in [12.5, 18.5], Y in [-83.5, +83.5]
    )
    car = center_blk.union(yoke_bridge)

    # Inner double-shear clevis ears at Y = +/- [39.0, 55.0] (4.0 mm gap to LM8LUU sleeve -> clears M8x80 bolt tip!)
    # Outer double-shear clevis ears at Y = +/- [72.0, 83.5] (2.0 mm clear of Arm_S1_Inner & Side Rail!)
    for sy in (-1, 1):
        iy0 = Y_INNER_IN if sy > 0 else -Y_INNER_OUT
        i_ear = (
            cq.Workplane("XY", origin=(0, 0, 12.5))
            .moveTo(x_pos - 14.0, iy0)
            .rect(28.0, Y_INNER_OUT - Y_INNER_IN, centered=False)
            .extrude(39.5)  # Z in [12.5, 52.0]
        )
        oy0 = 72.0 if sy > 0 else -Y_ARM_OUT_MAX
        o_ear = (
            cq.Workplane("XY", origin=(0, 0, 12.5))
            .moveTo(x_pos - 14.0, oy0)
            .rect(28.0, Y_ARM_OUT_MAX - 72.0, centered=False)
            .extrude(37.5)  # Z in [12.5, 50.0] -> 19.7+ mm clear below Arm_S1_Outer at ALL lift angles!
        )
        car = car.union(i_ear).union(o_ear)

    for sy in (-1, 1):
        bh = make_teardrop_bore_yz(x0 - 1.0, CARRIAGE_LEN + 2.0, sy * Y_ROD, Z_BOT_PIVOT, BORE_LM8LUU, crown_add=1.0, up_sign=1.0)
        car = car.cut(bh)

    # T8x2 brass nut flange recess (X = x0..x0+4.0), barrel bore (x0..x0+19), open rear nut-access bore Ø24 (x0+18..x0+46)
    nut_flange = (
        cq.Workplane("YZ", origin=(x0 - 0.5, 0, 0))
        .center(0, Z_BOT_PIVOT)
        .circle(22.6 / 2.0)
        .extrude(4.5)
    )
    nut_barrel = (
        cq.Workplane("YZ", origin=(x0 - 1.0, 0, 0))
        .center(0, Z_BOT_PIVOT)
        .circle(10.8 / 2.0)
        .extrude(22.0)
    )
    rear_access = make_teardrop_bore_yz(x0 + 18.0, CARRIAGE_LEN - 17.0, 0, Z_BOT_PIVOT, 24.0, crown_add=1.2, up_sign=1.0)
    car = car.cut(nut_flange).cut(nut_barrel).cut(rear_access)

    # 4x M3x20 through-bolts (Ø3.5) from brass nut flange through 14 mm solid web into captive M3 hex pockets at x0+15.1..18.5!
    for ang_deg in (45, 135, 225, 315):
        a = math.radians(ang_deg)
        ny = 8.0 * math.cos(a)
        nz = Z_BOT_PIVOT + 8.0 * math.sin(a)
        nh = (
            cq.Workplane("YZ", origin=(x0 + 3.0, 0, 0))
            .center(ny, nz)
            .circle(M3_CLR / 2.0)
            .extrude(17.0)
        )
        npk = (
            cq.Workplane("YZ", origin=(x0 + 15.1, 0, 0))
            .center(ny, nz)
            .polygon(6, hex_cd(M3_AF))
            .extrude(3.5)
        )
        car = car.cut(nh).cut(npk)

    # Double-shear Ø8.25 M8x80 bolt bores through BOTH inner ear [39..55] & outer ear [72..83.5] + top-drop captive M8 Nyloc slots!
    for sy in (-1, 1):
        y_cut_max = (Y_ARM_OUT_MAX + 1.5) if sy > 0 else (-Y_INNER_IN + 1.5)
        ph = make_teardrop_bore_xz(y_cut_max, Y_ARM_OUT_MAX - Y_INNER_IN + 3.0, x_pos, Z_BOT_PIVOT, 8.25, crown_add=0.6, up_sign=1.0)
        y_n_max = 47.6 if sy > 0 else -39.2
        m8_slot = make_drop_nut_slot_xz(x_pos, y_n_max, Z_BOT_PIVOT, M8_AF, M8_NYLOC_H, 54.0)
        car = car.cut(ph).cut(m8_slot)

    return car


def build_scissor_arm(p1_xz, p2_xz, y_min, y_max):
    """08_Scissor_Arm_180mm: 12 x 30 mm rounded-end link with 3x Ø8.30 precision pivot bores."""
    x1, z1 = p1_xz
    x2, z2 = p2_xz
    length = math.hypot(x2 - x1, z2 - z1)
    angle_deg = math.degrees(math.atan2(z2 - z1, x2 - x1))
    thickness = y_max - y_min

    arm = (
        cq.Workplane("XZ", origin=(0, 0, 0))
        .center(length / 2.0, 0.0)
        .slot2D(length + ARM_W, ARM_W, 0.0)
        .extrude(thickness)
    )
    for hx in (0.0, length / 2.0, length):
        h = (
            cq.Workplane("XZ", origin=(0, 1.0, 0))
            .center(hx, 0.0)
            .circle(BORE_PIVOT / 2.0)
            .extrude(thickness + 2.0)
        )
        arm = arm.cut(h)

    arm = arm.rotate((0, 0, 0), (0, 1, 0), -angle_deg)
    arm = arm.translate((x1, y_max, z1))
    return arm


def build_washer_or_spacer(x, z, y_min, y_max, od=16.0, id_=8.4):
    h = y_max - y_min
    return (
        cq.Workplane("XZ", origin=(0, y_max, 0))
        .center(x, z)
        .circle(od / 2.0)
        .circle(id_ / 2.0)
        .extrude(h)
    )


def build_top_platform_chassis(z_top_pivot):
    """
    10_Top_Platform_Chassis: 246 x 204 mm (A1 safe!), prints UPSIDE DOWN with ZERO supports!
    100% ZERO-CUTTING: houses pre-cut Ø8x150 mm linear rods + bottom-drop captive M8 Nyloc slots for TopFix bolts!
    """
    z_deck_bot = z_top_pivot + DECK_CLEAR
    z_deck_top = z_deck_bot + DECK_T

    deck = (
        cq.Workplane("XY", origin=(0, 0, z_deck_bot))
        .rect(246.0, 204.0)
        .extrude(DECK_T)
        .edges("|Z").fillet(8.0)
    )

    rail_z0 = z_top_pivot - 13.0
    rail_h = z_deck_bot - rail_z0
    for sy in (-1, 1):
        y0 = Y_RAIL_IN if sy > 0 else -Y_RAIL_OUT
        rail = (
            cq.Workplane("XY", origin=(0, 0, rail_z0))
            .moveTo(-119.0, y0)
            .rect(238.0, Y_RAIL_OUT - Y_RAIL_IN, centered=False)
            .extrude(rail_h + 1.0)
        )
        y_ear0 = Y_INNER_IN if sy > 0 else -Y_INNER_OUT
        ear = (
            cq.Workplane("XY", origin=(0, 0, rail_z0))
            .moveTo(-118.0, y_ear0)
            .rect(32.0, Y_INNER_OUT - Y_INNER_IN, centered=False)
            .extrude(rail_h + 1.0)
        )
        deck = deck.union(rail).union(ear)

        y_cut_max = (Y_RAIL_OUT + 1.0) if sy > 0 else (-Y_INNER_IN + 1.0)
        fh = (
            cq.Workplane("XZ", origin=(0, y_cut_max, 0))
            .center(X_FIXED, z_top_pivot)
            .circle(BORE_PIVOT / 2.0)
            .extrude(Y_RAIL_OUT - Y_INNER_IN + 2.0)
        )
        # Bottom-drop captive M8 Nyloc nut slot (opens toward -Z = UP on bed when printed upside down -> ZERO supports!)
        y_n_max = 47.6 if sy > 0 else -39.2
        m8_slot = make_drop_nut_slot_xz(X_FIXED, y_n_max, z_top_pivot, M8_AF, M8_NYLOC_H, rail_z0 - 2.0)
        y_slot_max = (Y_RAIL_OUT + 1.0) if sy > 0 else (-Y_RAIL_IN + 1.0)
        sl = (
            cq.Workplane("XZ", origin=(0, y_slot_max, 0))
            .center(36.0, z_top_pivot)
            .slot2D(72.0 + SLOT_W, SLOT_W, 0.0)
            .extrude(Y_RAIL_OUT - Y_RAIL_IN + 2.0)
        )
        deck = deck.cut(fh).cut(m8_slot).cut(sl)

    # Integrated top linear rod blocks (X[-47,-39.5] & [99,111], Y in +/- [17.5, 30.5]) -> r=43.20 clears Ø85.5 pocket!
    for (rx0, rx1) in (TOP_LEFT_ROD_X, TOP_RIGHT_ROD_X):
        for sy in (-1, 1):
            ry0 = 17.5 if sy > 0 else -30.5
            rb = (
                cq.Workplane("XY", origin=(0, 0, z_top_pivot - 10.0))
                .moveTo(rx0, ry0)
                .rect(rx1 - rx0, 13.0, centered=False)
                .extrude((z_deck_bot - (z_top_pivot - 10.0)) + 1.0)
            )
            deck = deck.union(rb)
    for sy in (-1, 1):
        # Pre-cut 150.0 mm top rod sits in X[-45.0, +105.0] (151.0 mm bore w/ 0.5 mm clearance each end!)
        rh = make_teardrop_bore_yz(
            TOP_ROD_X0 - 0.5,
            (TOP_ROD_X1 + 0.5) - (TOP_ROD_X0 - 0.5),
            sy * Y_ROD, z_top_pivot, BORE_ROD_FIX, crown_add=0.6, up_sign=-1.0,
        )
        deck = deck.cut(rh)

    # Lazy Susan straight-through Ø65.25 bore + Ø85.5 x 4.0 underside pocket for Retainer Ring
    ls_bore = cq.Workplane("XY", origin=(0, 0, z_deck_bot - 1.0)).circle(BORE_6810_OD / 2.0).extrude(DECK_T + 2.0)
    ret_pocket = cq.Workplane("XY", origin=(0, 0, z_deck_bot - 0.5)).circle((LS_STATOR_OD + 0.5) / 2.0).extrude(4.5)
    deck = deck.cut(ls_bore).cut(ret_pocket)
    for k in range(6):
        a = math.radians(k * 60.0 + 30.0)
        bh = (
            cq.Workplane("XY", origin=(LS_STATOR_BCD_R * math.cos(a), LS_STATOR_BCD_R * math.sin(a), z_deck_bot - 1.0))
            .circle(M4_CLR / 2.0)
            .extrude(DECK_T + 2.0)
        )
        deck = deck.cut(bh)

    # Inverted NEMA 17 recess (4 mm up into deck) + Ø23.2 pilot + 4x slotted M3 clearance holes
    n17_pocket = cq.Workplane("XY", origin=(NEMA17_X, 0, z_deck_bot - 0.5)).rect(NEMA17_W + 1.4, NEMA17_W + 1.4).extrude(4.5)
    n17_pilot  = cq.Workplane("XY", origin=(NEMA17_X, 0, z_deck_bot - 1.0)).circle(23.2 / 2.0).extrude(DECK_T + 2.0)
    deck = deck.cut(n17_pocket).cut(n17_pilot)
    for sx in (-1, 1):
        for sy in (-1, 1):
            sl_m3 = (
                cq.Workplane("XY", origin=(NEMA17_X + sx * 15.5, sy * 15.5, z_deck_bot - 1.0))
                .slot2D(5.6, M3_CLR, 0.0)
                .extrude(DECK_T + 2.0)
            )
            deck = deck.cut(sl_m3)

    return deck


def build_top_passive_carriage(x_pos, z_top_pivot):
    """
    11_Top_Passive_Carriage: Reinforced dual-LM8LUU top scissor slider carriage (Y_ROD = +/-24 mm).
      - Widened 22.0 x 26.0 mm LM8LUU sleeves (3.35 mm side walls, 5.35 mm top/bot walls)
      - Outer pivot bosses Y=+/-[39, 55] w/ top-drop captive M8 Nyloc nut slots (joined via 7 mm lower web -> clears M8 bolt tip!)
    """
    x0 = x_pos - CARRIAGE_LEN / 2.0
    sleeves = None
    for sy in (-1, 1):
        y0 = 13.0 if sy > 0 else -35.0
        s = (
            cq.Workplane("XY", origin=(0, 0, z_top_pivot - 13.0))
            .moveTo(x0, y0)
            .rect(CARRIAGE_LEN, 22.0, centered=False)
            .extrude(26.0)
        )
        sleeves = s if sleeves is None else sleeves.union(s)

    bridge = (
        cq.Workplane("XY", origin=(0, 0, z_top_pivot - 6.0))
        .moveTo(x_pos - 16.0, -14.0)
        .rect(32.0, 28.0, centered=False)
        .extrude(12.0)
    )
    bosses = None
    for sy in (-1, 1):
        y0 = Y_INNER_IN if sy > 0 else -Y_INNER_OUT
        b = (
            cq.Workplane("XY", origin=(0, 0, z_top_pivot - 13.0))
            .moveTo(x_pos - 14.0, y0)
            .rect(28.0, Y_INNER_OUT - Y_INNER_IN, centered=False)
            .extrude(26.0)
        )
        # 7 mm lower connecting web (Z = z_top - 13..-6, Y = +/- [34, 40]) joins sleeve & boss cleanly below M8x80 bolt tip!
        wy0 = 34.0 if sy > 0 else -40.0
        web = (
            cq.Workplane("XY", origin=(0, 0, z_top_pivot - 13.0))
            .moveTo(x_pos - 14.0, wy0)
            .rect(28.0, 6.0, centered=False)
            .extrude(7.0)
        )
        part_side = b.union(web)
        bosses = part_side if bosses is None else bosses.union(part_side)

    car = sleeves.union(bridge).union(bosses)

    for sy in (-1, 1):
        bh = make_teardrop_bore_yz(x0 - 1.0, CARRIAGE_LEN + 2.0, sy * Y_ROD, z_top_pivot, BORE_LM8LUU, crown_add=1.0, up_sign=1.0)
        y_cut_max = (Y_INNER_OUT + 1.0) if sy > 0 else (-Y_INNER_IN + 1.0)
        ph = make_teardrop_bore_xz(y_cut_max, Y_INNER_OUT - Y_INNER_IN + 2.0, x_pos, z_top_pivot, 8.25, crown_add=0.6, up_sign=1.0)
        y_n_max = 47.6 if sy > 0 else -39.2
        m8_slot = make_drop_nut_slot_xz(x_pos, y_n_max, z_top_pivot, M8_AF, M8_NYLOC_H, z_top_pivot + 15.0)
        car = car.cut(bh).cut(ph).cut(m8_slot)

    return car


def build_ls_bottom_retainer_ring(z_deck_top):
    """12_LS_Bottom_Retainer_Ring: Ø85.0 OD flush in Ø85.5 underside pocket (6x M4x20 through-bolts on Ø75.5 BCD)."""
    ring = (
        cq.Workplane("XY", origin=(0, 0, z_deck_top - 10.0))
        .circle(LS_STATOR_OD / 2.0)
        .circle(58.5 / 2.0)
        .extrude(4.0)
    )
    for k in range(6):
        a = math.radians(k * 60.0 + 30.0)
        h = (
            cq.Workplane("XY", origin=(LS_STATOR_BCD_R * math.cos(a), LS_STATOR_BCD_R * math.sin(a), z_deck_top - 11.0))
            .circle(M4_CLR / 2.0)
            .extrude(6.0)
        )
        ring = ring.cut(h)
    return ring


def build_ls_stator_housing(z_deck_top):
    """
    13_LS_Stator_Housing: Ø85.0 OD, dual 6810-2RS pockets w/ 6 mm positive shoulder.
    HEAT-FREE: 6x M4x20 through-bolts on Ø75.5 mm BCD (R = 37.75 mm) with tangentially-aligned top-drop
    captive M4 hex nut pockets (floor at Z_rel = +6.2 -> M4 nut at +6.2..+9.4; M4x20 bolt from Z_rel=-10
    ends at +10.0 -> 100% nut engagement, 5.0 mm below spinning rotor, ZERO bearing or outer-wall clash!).
    """
    housing = (
        cq.Workplane("XY", origin=(0, 0, z_deck_top))
        .circle(LS_STATOR_OD / 2.0)
        .circle(60.0 / 2.0)
        .extrude(14.0)
    )
    b_low = cq.Workplane("XY", origin=(0, 0, z_deck_top - 0.5)).circle(BORE_6810_OD / 2.0).extrude(1.55)
    b_top = cq.Workplane("XY", origin=(0, 0, z_deck_top + 7.0)).circle(BORE_6810_OD / 2.0).extrude(7.5)
    housing = housing.cut(b_low).cut(b_top)

    for k in range(6):
        ang_deg = k * 60.0 + 30.0
        a = math.radians(ang_deg)
        bx, by = LS_STATOR_BCD_R * math.cos(a), LS_STATOR_BCD_R * math.sin(a)
        h = cq.Workplane("XY", origin=(bx, by, z_deck_top - 1.0)).circle(M4_CLR / 2.0).extrude(16.0)
        # Tangentially oriented hex pocket (flats parallel to inner/outer circle -> radial half-width = 3.725 mm!)
        # Floor at Z_rel = +6.2 mm -> M4x20 from retainer bottom (-10.0) reaches +10.0 (100% in nut, 5 mm below rotor!)
        npk = (
            cq.Workplane("XY", origin=(bx, by, z_deck_top + 6.2))
            .polygon(6, hex_cd(M4_AF))
            .extrude(8.3)
            .rotate((bx, by, z_deck_top + 6.2), (bx, by, z_deck_top + 7.2), ang_deg - 30.0)
        )
        housing = housing.cut(h).cut(npk)
    return housing


def build_ls_inner_spacer(z_deck_top):
    """14_LS_Inner_Spacer_Sleeve: Precision printed spacer separating the two 6810-2RS inner races (Z_rel = 1..7)."""
    return (
        cq.Workplane("XY", origin=(0, 0, z_deck_top + 1.0))
        .circle(55.5 / 2.0)
        .circle(50.25 / 2.0)
        .extrude(6.0)
    )


def build_ls_geared_rotor(z_deck_top, pan_deg=0.0):
    """
    15_LS_Geared_Rotor_55T: Prints UPSIDE DOWN with ZERO supports! 100% HEAT-FREE!
      - Top disc: Ø104 x 9.5 mm (Z_rel = 15.0..24.5)
      - Central shaft: Z_rel = -5.4..+14.5 (0.6 mm shorter than 20.0 mm bearing stack -> positive axial
        clamping preload via Axial Keeper Plate with ZERO screen wobble!)
      - 6x M5x16 neck bolts on Ø86 BCD (R=43 mm) w/ flush UNDERSIDE captive M5 hex pockets (Z_rel = 15.0..19.6)!
      - 4x M4x35 axial keeper THROUGH-BOLTS (+1 mm washer) on Ø34 BCD (R=17 mm) into flush TOP-FACE M4 hex pockets
        (Z_rel = 19.8..24.5) -> prestresses PETG-CF shaft in Z-compression!
      - Integral downward 55T m=2.0 involute spur gear skirt (Z_rel = 6.0..18.0, ID=95 -> 5.0 mm clear of Ø85 stator!).
    """
    disc = cq.Workplane("XY", origin=(0, 0, z_deck_top + 15.0)).circle(104.0 / 2.0).extrude(9.5)
    boss = cq.Workplane("XY", origin=(0, 0, z_deck_top + 14.0)).circle(55.5 / 2.0).extrude(1.5)
    # 0.6 mm axial preload draw gap at bottom (Z_rel = -5.4 instead of -6.0) so Keeper Plate clamps bearings, NOT shaft!
    shaft = cq.Workplane("XY", origin=(0, 0, z_deck_top - 5.4)).circle(SHAFT_6810_ID / 2.0).extrude(19.9)
    gear_ring = build_spur_gear_solid(Z_ROTOR, 12.0, module=GEAR_M, backlash=GEAR_BACKLASH, inner_bore_d=95.0)
    gear_ring = gear_ring.translate((0, 0, z_deck_top + 6.0))
    rotor = disc.union(boss).union(shaft).union(gear_ring)

    # Central Ø22 low-voltage wire bore
    cbore = cq.Workplane("XY", origin=(0, 0, z_deck_top - 7.0)).circle(22.0 / 2.0).extrude(33.0)
    rotor = rotor.cut(cbore)

    # 6x M5 Neck mounting holes on Ø86 BCD (R=43) + flush UNDERSIDE captive M5 hex pockets (Z_rel = 15.0..19.6)!
    for k in range(6):
        a = math.radians(k * 60.0)
        bx, by = LS_NECK_BCD_R * math.cos(a), LS_NECK_BCD_R * math.sin(a)
        mh = cq.Workplane("XY", origin=(bx, by, z_deck_top + 14.0)).circle(M5_CLR / 2.0).extrude(11.5)
        npk = (
            cq.Workplane("XY", origin=(bx, by, z_deck_top + 14.5))
            .polygon(6, hex_cd(M5_AF))
            .extrude(M5_H + 0.5)
        )
        rotor = rotor.cut(mh).cut(npk)

    # 4x M4 FULL-LENGTH axial keeper through-bolts (Ø34 BCD, R=17) + flush TOP-FACE M4 hex pockets (Z_rel = 19.8..24.5)
    for k in range(4):
        a = math.radians(k * 90.0 + 45.0)
        bx, by = 17.0 * math.cos(a), 17.0 * math.sin(a)
        kh = cq.Workplane("XY", origin=(bx, by, z_deck_top - 7.0)).circle(M4_CLR / 2.0).extrude(33.0)
        npk = (
            cq.Workplane("XY", origin=(bx, by, z_deck_top + 19.8))
            .polygon(6, hex_cd(M4_AF))
            .extrude(5.5)
        )
        rotor = rotor.cut(kh).cut(npk)

    if abs(pan_deg) > 1e-6:
        rotor = rotor.rotate((0, 0, 0), (0, 0, 1), pan_deg)
    return rotor


def build_ls_axial_keeper(z_deck_top, pan_deg=0.0):
    """16_LS_Axial_Keeper_Plate: Locks rotor axially via 4x M4x35 through-bolts + M4 washers up through rotor shaft."""
    keeper = (
        cq.Workplane("XY", origin=(0, 0, z_deck_top - 10.0))
        .circle(56.5 / 2.0)
        .circle(22.0 / 2.0)
        .extrude(4.0)
    )
    for k in range(4):
        a = math.radians(k * 90.0 + 45.0)
        kh = (
            cq.Workplane("XY", origin=(17.0 * math.cos(a), 17.0 * math.sin(a), z_deck_top - 10.5))
            .circle(M4_CLR / 2.0)
            .extrude(5.0)
        )
        keeper = keeper.cut(kh)
    if abs(pan_deg) > 1e-6:
        keeper = keeper.rotate((0, 0, 0), (0, 0, 1), pan_deg)
    return keeper


def build_pan_pinion(z_deck_top, pan_deg=0.0):
    """
    17_Pan_Pinion_15T: True 15T m=2.0 involute spur pinion (0.20 mm backlash for 0.6 mm PETG-CF).
    HEAT-FREE: Drop-in captive M3 hex nut pocket in the hub locks an M3x8 screw straight onto the NEMA 17 D-flat!
    """
    pinion_phase = -pan_deg * (Z_ROTOR / Z_PINION)
    gear = build_spur_gear_solid(Z_PINION, 11.0, module=GEAR_M, backlash=GEAR_BACKLASH, phase_deg=pinion_phase)
    gear = gear.translate((0, 0, 5.0))  # teeth Z_local = 5..16 (Z_rel = 7..18)
    hub = cq.Workplane("XY").circle(21.0 / 2.0).extrude(5.5)  # hub Z_local = 0..5.5 (Z_rel = 2..7.5)
    part = gear.union(hub)

    # Ø5.25 shaft bore
    bore = cq.Workplane("XY", origin=(0, 0, -1.0)).circle(BORE_NEMA17_SHAFT / 2.0).extrude(18.0)
    part = part.cut(bore)

    # Radial M3 clearance hole along +Y at Z_local = 3.3 + drop-in M3 captive hex nut slot from bottom (Z_local = 0..7.0)!
    set_h = (
        cq.Workplane("XZ", origin=(0, 12.0, 0))
        .center(0, 3.3)
        .circle(M3_CLR / 2.0)
        .extrude(12.0)
    )
    # Nut slot centered at Y = 6.15 mm (width M3_AF=5.95 in X, thick M3_H=2.9 in Y, Z_local up to 7.0 mm -> 100% inside hub!)
    nut_slot = (
        cq.Workplane("XY", origin=(0, 0, -0.5))
        .moveTo(-M3_AF / 2.0, 4.7)
        .rect(M3_AF, M3_H, centered=False)
        .extrude(7.5)
    )
    part = part.cut(set_h).cut(nut_slot)
    part = part.translate((NEMA17_X, 0.0, z_deck_top + 2.0))
    return part


def build_monitor_neck(z_ls_top, pan_deg=0.0):
    """
    18_Monitor_Neck_Column: Heavy-duty gusseted riser column w/ 5-POSITION ADJUSTABLE VESA 75/100 MOUNT!
      - Prints ON SIDE (244.0 mm long -> 12 mm margin on Bambu Lab A1) for continuous PETG-CF fibers!
      - Ø102 x 8 mm base flange w/ 6x M5x16 holes (1.5 mm top counterbores -> flush at rotor bottom!)
      - Underside 2.0 mm axial-keeper bolt tip relief pockets at R=17 mm (45/135/225/315 deg)
      - 2x internal M6x255 mm steel tie-rod channels w/ FLUSH BOTTOM CAPTIVE M6 HEX NUT POCKETS (6.5 mm deep -> zero rotor clash!)
      - 60 mm wide front mounting spine (X = +/-30 mm) w/ 7 PAIRS of side-entry captive M5 nut slots (every 20 mm):
        gives 5 discrete VESA heights (-60, -40, -20, 0, +20 mm) using 4x M5x20 bolts!
        Because the spine is 60 mm wide (< 75 mm VESA 75!), BOTH VESA 75x75 and 100x100 have 100% open rear access
        at EVERY single height setting!
      - External rear cable exit port (20 x 32 mm rounded slot) so monitor power/DP cables route cleanly outside!
    """
    flange = cq.Workplane("XY", origin=(0, 0, z_ls_top)).circle(102.0 / 2.0).extrude(8.0)
    col_h = NECK_COL_H_TOTAL - 6.0  # spans z_ls_top + 6.0 .. z_ls_top + 244.0
    col = (
        cq.Workplane("XY", origin=(0, 0, z_ls_top + 6.0))
        .moveTo(-24.0, -21.0)
        .rect(48.0, 46.0, centered=False)
        .extrude(col_h)
    )
    gusset = (
        cq.Workplane("YZ", origin=(-12.0, 0, 0))
        .polyline([
            (-44.0, z_ls_top + 8.0),
            (-20.0, z_ls_top + 8.0),
            (-20.0, z_ls_top + 115.0),
        ])
        .close()
        .extrude(24.0)
    )
    # 60 mm wide (X in [-30, +30]) front multi-height VESA mounting spine (Y in [11.5, 25.0], Z_rel in [96, 244])
    spine = (
        cq.Workplane("XY", origin=(0, 0, z_ls_top + 96.0))
        .moveTo(-30.0, 11.5)
        .rect(60.0, 13.5, centered=False)
        .extrude(NECK_COL_H_TOTAL - 96.0)
    )
    # Smooth 45-deg lower wing transitions from X=+/-24 out to +/-30 (Z_rel 90..96)
    wing_l = (
        cq.Workplane("XZ", origin=(0, 25.0, 0))
        .polyline([(-30.0, z_ls_top + 96.0), (-24.0, z_ls_top + 96.0), (-24.0, z_ls_top + 90.0)])
        .close()
        .extrude(13.5)
    )
    wing_r = (
        cq.Workplane("XZ", origin=(0, 25.0, 0))
        .polyline([(30.0, z_ls_top + 96.0), (24.0, z_ls_top + 96.0), (24.0, z_ls_top + 90.0)])
        .close()
        .extrude(13.5)
    )

    neck = flange.union(col).union(gusset).union(spine).union(wing_l).union(wing_r)

    hollow = (
        cq.Workplane("XY", origin=(0, 0, z_ls_top - 1.0))
        .moveTo(-10.0, -9.0)
        .rect(20.0, 20.0, centered=False)
        .extrude(NECK_COL_H_TOTAL + 4.0)
    )
    # External rear cable-exit window above gusset (20 mm wide x 32 mm tall) for power/video slack loop
    rear_cable_port = (
        cq.Workplane("XZ", origin=(0, -8.0, 0))
        .center(0.0, z_ls_top + 140.0)
        .slot2D(32.0, 20.0, 90.0)
        .extrude(16.0)
    )
    neck = neck.cut(hollow).cut(rear_cable_port)

    # 6x M5x16 clearance holes on Ø86 BCD (R=43 mm) + 1.5 mm top counterbores -> bolt stops flush at rotor bottom!
    for k in range(6):
        a = math.radians(k * 60.0)
        bx, by = LS_NECK_BCD_R * math.cos(a), LS_NECK_BCD_R * math.sin(a)
        mh = cq.Workplane("XY", origin=(bx, by, z_ls_top - 1.0)).circle(M5_CLR / 2.0).extrude(10.0)
        cb = cq.Workplane("XY", origin=(bx, by, z_ls_top + 6.5)).circle(9.6 / 2.0).extrude(2.5)
        neck = neck.cut(mh).cut(cb)

    # 4x underside 2.0 mm relief pockets at R=17 mm (45/135/225/315 deg) for axial keeper M4x35 bolt tips
    for k in range(4):
        a = math.radians(k * 90.0 + 45.0)
        rel = cq.Workplane("XY", origin=(17.0 * math.cos(a), 17.0 * math.sin(a), z_ls_top - 0.5)).circle(9.0 / 2.0).extrude(2.5)
        neck = neck.cut(rel)

    # 2x internal PRE-CUT M6x200 mm Class 12.9 SHCS tie-bolts (ZERO CUTTING!)
    # Recessed Ø10.8 mm top access bore from top (Z_rel=244) down to Z_rel=200.0 (head + 1.6 mm washer seat at 200..207.6)
    # -> 200 mm shank runs down to Z_rel=+1.6 mm, engaging 100% of flush bottom captive M6 nut (+1.5..+6.5 mm)!
    for sx in (-1, 1):
        tx = sx * 17.5
        tr = cq.Workplane("XY", origin=(tx, 2.0, z_ls_top - 1.0)).circle(M6_CLR / 2.0).extrude(205.0)
        top_cb = cq.Workplane("XY", origin=(tx, 2.0, z_ls_top + 200.0)).circle(10.8 / 2.0).extrude(46.0)
        m6_bot_pk = (
            cq.Workplane("XY", origin=(tx, 2.0, z_ls_top - 0.5))
            .polygon(6, hex_cd(M6_AF))
            .extrude(7.0)  # Z = z_ls_top..z_ls_top+6.5 -> M6 nut (5.0 mm) sits 1.5 mm recessed above Rotor!
            .rotate((tx, 2.0, z_ls_top), (tx, 2.0, z_ls_top + 1.0), 30.0)
        )
        neck = neck.cut(tr).cut(top_cb).cut(m6_bot_pk)

    # 7 PAIRS (14 total) of M5x20 blind clearance holes (Y=25.0..8.5 -> 3.2 mm clear of M6 tie-rods!)
    # + side-entry captive M5 hex nut slots at Y=14.0..18.6 (6.4 mm solid front wall, 2.5 mm solid rear lip!)
    # Flats parallel to X chute walls -> nuts slide straight in from X=+/-30 mm!
    for z_rel in VESA_SLOT_ZS:
        zr = z_ls_top + z_rel
        for sx in (-1, 1):
            bx = sx * VESA_MOUNT_X
            vh = (
                cq.Workplane("XZ", origin=(0, 26.0, 0))
                .center(bx, zr)
                .circle(M5_CLR / 2.0)
                .extrude(17.5)  # Y = 26.0 down to 8.5 mm (M5x20 tip at Y = 9.5 mm!)
            )
            hex_pk = (
                cq.Workplane("XZ", origin=(0, 18.6, 0))
                .center(bx, zr)
                .polygon(6, hex_cd(M5_AF))
                .extrude(M5_H)  # Y = 14.0..18.6 mm
            )
            x_ch0 = bx if sx > 0 else -31.5
            x_ch_len = (31.5 - bx) if sx > 0 else (bx - (-31.5))
            chute = (
                cq.Workplane("XZ", origin=(0, 18.6, 0))
                .moveTo(x_ch0, zr - M5_AF / 2.0)
                .rect(x_ch_len, M5_AF, centered=False)
                .extrude(M5_H)
            )
            neck = neck.cut(vh).cut(hex_pk).cut(chute)

    if abs(pan_deg) > 1e-6:
        neck = neck.rotate((0, 0, 0), (0, 0, 1), pan_deg)
    return neck


def build_vesa_plate(z_ls_top, pan_deg=0.0, vesa_h_rel=NECK_TO_VESA_H):
    """19_VESA_75_100_Plate: 130 x 130 x 10 mm VESA 75/100 plate w/ 44 x 40 mm counterbored M5x20 holes (fits all 5 neck heights!)."""
    z_vesa = z_ls_top + vesa_h_rel
    plate = (
        cq.Workplane("XZ", origin=(0, 35.0, 0))
        .center(0.0, z_vesa)
        .rect(130.0, 130.0)
        .extrude(10.0)
        .edges("|Y").fillet(6.0)
    )
    ch = cq.Workplane("XZ", origin=(0, 36.0, 0)).center(0.0, z_vesa).circle(12.0).extrude(12.0)
    plate = plate.cut(ch)

    for half in (50.0, 37.5):
        for sx in (-1, 1):
            for sz in (-1, 1):
                vh = (
                    cq.Workplane("XZ", origin=(0, 36.0, 0))
                    .center(sx * half, z_vesa + sz * half)
                    .circle(4.6 / 2.0)
                    .extrude(12.0)
                )
                plate = plate.cut(vh)

    for sx in (-1, 1):
        for sz in (-1, 1):
            th = (
                cq.Workplane("XZ", origin=(0, 36.0, 0))
                .center(sx * VESA_MOUNT_X, z_vesa + sz * VESA_MOUNT_DZ)
                .circle(M5_CLR / 2.0)
                .extrude(12.0)
            )
            cb = (
                cq.Workplane("XZ", origin=(0, 35.5, 0))
                .center(sx * VESA_MOUNT_X, z_vesa + sz * VESA_MOUNT_DZ)
                .circle(10.0 / 2.0)
                .extrude(6.0)  # Counterbore depth 5.5 mm (Y = 29.5..35.0) -> M5 head (5.0 mm) flush recessed!
            )
            plate = plate.cut(th).cut(cb)

    if abs(pan_deg) > 1e-6:
        plate = plate.rotate((0, 0, 0), (0, 0, 1), pan_deg)
    return plate


def build_desk_c_clamp(x_center):
    """
    20_Desk_C_Clamp_Bracket: Heavy-duty bolt-on rear desk C-clamp (fits 10-48 mm desks w/ pad; 58 mm raw jaw!).
      - Bolts to base rear via 2x M6x25 through-bolts + open top M6 hex nuts (X = x_center +/- 10, Y = -106.5)
      - R=6.0 mm internal stress-relief fillet at bottom jaw corner (-114.5, -58.0) prevents PETG-CF cracking!
      - Bottom jaw (Z = -74..-58, 16 mm thick) features a CAPTIVE M10 HEX NUT POCKET recessed 8.6 mm
        into the top face of the jaw (pure compression under clamping load — zero tapping/heat!).
    """
    w = 34.0
    r_in = 6.0
    r_out = 4.0
    k_arc = 1.0 - math.sqrt(0.5)
    clamp = (
        cq.Workplane("YZ", origin=(x_center - w / 2.0, 0, 0))
        .moveTo(-99.5, 10.0)
        .lineTo(-99.5, 22.0)
        .lineTo(-130.0 + r_out, 22.0)
        .threePointArc((-130.0 + r_out * k_arc, 22.0 - r_out * k_arc), (-130.0, 22.0 - r_out))
        .lineTo(-130.0, -74.0 + r_out)
        .threePointArc((-130.0 + r_out * k_arc, -74.0 + r_out * k_arc), (-130.0 + r_out, -74.0))
        .lineTo(-74.0, -74.0)
        .lineTo(-74.0, -58.0)
        .lineTo(-114.5 + r_in, -58.0)
        .threePointArc((-114.5 + r_in * k_arc, -58.0 + r_in * k_arc), (-114.5, -58.0 + r_in))
        .lineTo(-114.5, 10.0)
        .close()
        .extrude(w)
    )
    # 2x M6 through-holes in top foot
    for dx in (-10.0, 10.0):
        bh = cq.Workplane("XY", origin=(x_center + dx, -106.5, 9.0)).circle(M6_CLR / 2.0).extrude(14.0)
        clamp = clamp.cut(bh)

    # M10 bolt clearance hole + recessed captive M10 hex nut pocket on TOP of bottom jaw (Z = -66.6..-58.0)!
    bolt_h = cq.Workplane("XY", origin=(x_center, -94.0, -75.0)).circle(M10_CLR / 2.0).extrude(18.0)
    nut_pk = (
        cq.Workplane("XY", origin=(x_center, -94.0, -58.0 - M10_H))
        .polygon(6, hex_cd(M10_AF))
        .extrude(M10_H + 1.0)
    )
    clamp = clamp.cut(bolt_h).cut(nut_pk)
    return clamp


def build_clamp_thumb_knob(x_center, z_bottom=-105.0):
    """
    21_Clamp_Thumb_Knob: Ergonomic 6-lobe Ø46 x 15 mm hand-tightening knob!
    Press-fits directly onto a standard hardware-store M10 x 70 mm hex bolt head (17 mm AF)
    so you can tighten and loosen the desk clamp effortlessly by hand without any wrench!
    """
    knob = cq.Workplane("XY", origin=(x_center, -94.0, z_bottom)).circle(46.0 / 2.0).extrude(15.0)
    # Cut 6 ergonomic finger scallops around perimeter (Ø14 mm scallops on Ø48 mm circle)
    for k in range(6):
        a = math.radians(k * 60.0)
        sc = (
            cq.Workplane("XY", origin=(x_center + 24.5 * math.cos(a), -94.0 + 24.5 * math.sin(a), z_bottom - 1.0))
            .circle(13.0 / 2.0)
            .extrude(17.0)
        )
        knob = knob.cut(sc)
    # Snug M10 hex bolt-head socket recessed from bottom (7.5 mm deep, AF = 17.4 mm) + Ø10.6 shank bore up through top!
    head_pk = (
        cq.Workplane("XY", origin=(x_center, -94.0, z_bottom - 0.5))
        .polygon(6, hex_cd(17.4))
        .extrude(8.0)
    )
    shank_h = (
        cq.Workplane("XY", origin=(x_center, -94.0, z_bottom + 7.0))
        .circle(M10_CLR / 2.0)
        .extrude(9.0)
    )
    knob = knob.cut(head_pk).cut(shank_h)
    return knob


def build_clamp_pressure_pad(x_center, z_bot=-32.0):
    """
    22_Clamp_Pressure_Pad: Ø32 x 10 mm swivel desk protector pad!
    Rests loosely on top of the M10 bolt tip so the bolt spins freely inside the pad without scratching the desk!
    """
    pad = cq.Workplane("XY", origin=(x_center, -94.0, z_bot)).circle(32.0 / 2.0).extrude(10.0)
    # Loose swivel pocket on bottom (Ø11.0 x 5.5 mm deep) so M10 bolt tip turns freely inside it!
    tip_pk = cq.Workplane("XY", origin=(x_center, -94.0, z_bot - 0.5)).circle(11.0 / 2.0).extrude(6.0)
    return pad.cut(tip_pk)


# =============================================================================
# 4. COTS HARDWARE MODELS (EXACT REAL-WORLD DIMENSIONS FOR INTERFERENCE CHECK!)
# =============================================================================
def build_cots_nema23():
    body = (
        cq.Workplane("XY", origin=(0, 0, Z_BOT_PIVOT - 28.6))
        .moveTo(NEMA23_FACE_X - NEMA23_LEN, -28.6)
        .rect(NEMA23_LEN, 57.2, centered=False)
        .extrude(57.2)
    )
    boss = cq.Workplane("YZ", origin=(NEMA23_FACE_X, 0, 0)).center(0, Z_BOT_PIVOT).circle(38.1 / 2.0).extrude(1.6)
    shaft = cq.Workplane("YZ", origin=(NEMA23_FACE_X, 0, 0)).center(0, Z_BOT_PIVOT).circle(6.35 / 2.0).extrude(21.0)
    return body.union(boss).union(shaft)


def build_cots_coupler():
    c = cq.Workplane("YZ", origin=(COUPLER_XMIN, 0, 0)).center(0, Z_BOT_PIVOT).circle(COUPLER_OD / 2.0).extrude(COUPLER_XMAX - COUPLER_XMIN)
    b1 = cq.Workplane("YZ", origin=(COUPLER_XMIN - 0.5, 0, 0)).center(0, Z_BOT_PIVOT).circle(6.4 / 2.0).extrude(11.0)
    b2 = cq.Workplane("YZ", origin=(COUPLER_XMIN + 12.0, 0, 0)).center(0, Z_BOT_PIVOT).circle(8.05 / 2.0).extrude(14.0)
    return c.cut(b1).cut(b2)


def build_cots_leadscrew():
    # Pre-cut 200.0 mm ZYLtech Tr8x2 leadscrew (ZERO CUTTING!): X in [-43.0, +157.0] (passes cleanly out End Cap hole!)
    return cq.Workplane("YZ", origin=(-43.0, 0, 0)).center(0, Z_BOT_PIVOT).circle(8.0 / 2.0).extrude(200.0)


def build_cots_t8_brass_nut(x_pos):
    """Exact ReliaBot Tr8x2 flanged brass nut: 1.5 mm front boss + 3.5 mm Ø22 flange + 10.0 mm Ø10.2 rear barrel."""
    x0 = x_pos - CARRIAGE_LEN / 2.0
    front_boss = cq.Workplane("YZ", origin=(x0 - 1.0, 0, 0)).center(0, Z_BOT_PIVOT).circle(10.2 / 2.0).circle(8.1 / 2.0).extrude(1.5)
    flange = cq.Workplane("YZ", origin=(x0 + 0.5, 0, 0)).center(0, Z_BOT_PIVOT).circle(22.0 / 2.0).circle(8.1 / 2.0).extrude(3.5)
    barrel = cq.Workplane("YZ", origin=(x0 + 4.0, 0, 0)).center(0, Z_BOT_PIVOT).circle(10.2 / 2.0).circle(8.1 / 2.0).extrude(10.0)
    return front_boss.union(flange).union(barrel)


def build_cots_bearing_x(x0, length, od, id_):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).center(0, Z_BOT_PIVOT).circle(od / 2.0).circle(id_ / 2.0).extrude(length)


def build_cots_lm8luu(x_pos, y_pos, z_pos):
    return cq.Workplane("YZ", origin=(x_pos - 22.5, 0, 0)).center(y_pos, z_pos).circle(15.0 / 2.0).circle(8.05 / 2.0).extrude(45.0)


def build_cots_rod_x(x0, x1, y_pos, z_pos):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).center(y_pos, z_pos).circle(8.0 / 2.0).extrude(x1 - x0)


def build_cots_pin_y(x_pos, z_pos, y_min, y_max, d=8.0):
    return cq.Workplane("XZ", origin=(0, y_max, 0)).center(x_pos, z_pos).circle(d / 2.0).extrude(y_max - y_min)


def build_cots_6810_bearing(z_bot):
    return cq.Workplane("XY", origin=(0, 0, z_bot)).circle(65.0 / 2.0).circle(50.0 / 2.0).extrude(7.0)


def build_cots_nema17_inverted(z_deck_bot):
    z_face = z_deck_bot + 4.0
    body = cq.Workplane("XY", origin=(NEMA17_X, 0, z_face - NEMA17_L)).rect(NEMA17_W, NEMA17_W).extrude(NEMA17_L)
    boss = cq.Workplane("XY", origin=(NEMA17_X, 0, z_face)).circle(22.0 / 2.0).extrude(2.0)
    shaft = cq.Workplane("XY", origin=(NEMA17_X, 0, z_face)).circle(5.0 / 2.0).extrude(NEMA17_SHAFT_L)
    return body.union(boss).union(shaft)


def build_cots_m8_bolt_y(x_pos, z_pos, y_head_seat, length, direction=-1):
    """DIN 931 M8 hex bolt along Y: bearing face at y_head_seat; shank goes along `direction`, 13 mm AF x 5.3 mm head opposite."""
    cd = 13.0 / math.cos(math.radians(30.0))
    if direction < 0:
        # Head at y_head_seat .. y_head_seat + 5.3; shank at y_head_seat - length .. y_head_seat
        head = cq.Workplane("XZ", origin=(0, y_head_seat + 5.3, 0)).center(x_pos, z_pos).polygon(6, cd).extrude(5.3)
        shank = cq.Workplane("XZ", origin=(0, y_head_seat, 0)).center(x_pos, z_pos).circle(4.0).extrude(length)
    else:
        # Head at y_head_seat - 5.3 .. y_head_seat; shank at y_head_seat .. y_head_seat + length
        head = cq.Workplane("XZ", origin=(0, y_head_seat, 0)).center(x_pos, z_pos).polygon(6, cd).extrude(5.3)
        shank = cq.Workplane("XZ", origin=(0, y_head_seat + length, 0)).center(x_pos, z_pos).circle(4.0).extrude(length)
    return head.union(shank)


def build_cots_m10_clamp_bolt_and_nut(x_center):
    """Standard M10 x 70 mm hex bolt + captive M10 hex nut shown in clamping position (for ~25 mm desk!)."""
    head = cq.Workplane("XY", origin=(x_center, -94.0, -104.5)).polygon(6, hex_cd(16.9)).extrude(6.4)
    shank = cq.Workplane("XY", origin=(x_center, -94.0, -98.1)).circle(9.9 / 2.0).extrude(70.0)
    return head.union(shank)


def build_cots_m10_nut(x_center):
    return (
        cq.Workplane("XY", origin=(x_center, -94.0, -58.0 - 8.2))
        .polygon(6, hex_cd(16.9))
        .circle(10.1 / 2.0)
        .extrude(8.0)
    )


def build_cots_monitor_27in(z_ls_top, pan_deg=0.0):
    z_vesa = z_ls_top + NECK_TO_VESA_H
    mon = (
        cq.Workplane("XZ", origin=(0, MONITOR_BACK_Y + MONITOR_T, 0))
        .center(0.0, z_vesa)
        .rect(MONITOR_W, MONITOR_H)
        .extrude(MONITOR_T)
    )
    if abs(pan_deg) > 1e-6:
        mon = mon.rotate((0, 0, 0), (0, 0, 1), pan_deg)
    return mon


# =============================================================================
# 5. FULL PARAMETRIC ASSEMBLY BUILDER
# =============================================================================
def build_sunflower_assembly(theta_deg, pan_deg=0.0, include_monitor=True,
                             include_clamps=True, x_offset=0.0, prefix=""):
    th = math.radians(theta_deg)
    dx = L_ARM * math.cos(th)
    dz = L_ARM * math.sin(th)
    x_slide = X_FIXED + dx
    z_mid = Z_BOT_PIVOT + dz
    z_top = Z_BOT_PIVOT + 2.0 * dz
    z_deck_bot = z_top + DECK_CLEAR
    z_deck_top = z_deck_bot + DECK_T
    z_ls_top = z_deck_top + LS_H_ABOVE_DECK

    C_BASE   = (0.22, 0.34, 0.52)
    C_STRUCT = (0.30, 0.48, 0.72)
    C_ARM    = (0.90, 0.52, 0.16)
    C_CARR   = (0.20, 0.65, 0.52)
    C_GEAR   = (0.92, 0.74, 0.14)
    C_NECK   = (0.62, 0.28, 0.45)
    C_CLAMP  = (0.35, 0.40, 0.46)
    C_KNOB   = (0.88, 0.32, 0.24)   # Accent red-orange for clamp hand knobs & pads
    C_WASH   = (0.95, 0.95, 0.92)
    C_STEEL  = (0.72, 0.74, 0.78)
    C_BRASS  = (0.85, 0.68, 0.25)
    C_MOTOR  = (0.18, 0.18, 0.20)
    C_MON    = (0.14, 0.16, 0.20)

    parts = []
    def add(name, wp, col, printed=True):
        if abs(x_offset) > 1e-6:
            wp = wp.translate((x_offset, 0, 0))
        parts.append((f"{prefix}{name}", wp, col, printed))

    # --- BASE & LINEAR DRIVE ---
    add("01_Base_Plate", build_base_plate(), C_BASE, True)
    add("02_NEMA23_Motor_Mount", build_nema23_mount(), C_STRUCT, True)
    add("03_Left_Rod_Support", build_left_rod_support(), C_STRUCT, True)
    add("04_Right_Thrust_Bearing_Block", build_right_thrust_block(), C_STRUCT, True)
    add("05_Right_Bearing_End_Cap", build_right_end_cap(), C_CARR, True)
    add("06_Base_Side_Rail_L", build_base_side_rail(-1), C_STRUCT, True)
    add("06_Base_Side_Rail_R", build_base_side_rail(+1), C_STRUCT, True)
    add("06b_Fixed_Pivot_Inner_L", build_fixed_pivot_inner_block(-1), C_STRUCT, True)
    add("06b_Fixed_Pivot_Inner_R", build_fixed_pivot_inner_block(+1), C_STRUCT, True)
    add("07_Base_Drive_Carriage", build_base_drive_carriage(x_slide), C_CARR, True)

    if include_clamps:
        for tag, xc in (("L", -72.0), ("R", +72.0)):
            add(f"20_Desk_C_Clamp_{tag}", build_desk_c_clamp(xc), C_CLAMP, True)
            add(f"21_Clamp_Thumb_Knob_{tag}", build_clamp_thumb_knob(xc), C_KNOB, True)
            add(f"22_Clamp_Pressure_Pad_{tag}", build_clamp_pressure_pad(xc), C_KNOB, True)
            add(f"COTS_M10x70_Clamp_Bolt_{tag}", build_cots_m10_clamp_bolt_and_nut(xc), C_STEEL, False)
            add(f"COTS_M10_Captive_Nut_{tag}", build_cots_m10_nut(xc), C_STEEL, False)

    # COTS Base Drive Hardware
    add("COTS_NEMA23_Stepper", build_cots_nema23(), C_MOTOR, False)
    add("COTS_Jaw_Coupler_6.35_8", build_cots_coupler(), C_STEEL, False)
    add("COTS_T8x2_Leadscrew", build_cots_leadscrew(), C_STEEL, False)
    add("COTS_T8x2_Brass_Nut", build_cots_t8_brass_nut(x_slide), C_BRASS, False)
    add("COTS_M8_Thrust_Collar", build_cots_bearing_x(COLLAR_XMIN, COLLAR_XMAX - COLLAR_XMIN, COLLAR_OD, 8.05), C_STEEL, False)
    add("COTS_F8_16M_Thrust_Bearing", build_cots_bearing_x(102.0, 5.0, 16.0, 8.05), C_STEEL, False)
    add("COTS_608_2RS_Bearing", build_cots_bearing_x(112.0, 7.0, 22.0, 8.05), C_STEEL, False)
    for tag, sy in (("L", -1), ("R", +1)):
        add(f"COTS_Base_Linear_Rod_{tag}", build_cots_rod_x(BASE_ROD_X0, BASE_ROD_X1, sy * Y_ROD, Z_BOT_PIVOT), C_STEEL, False)
        add(f"COTS_Base_LM8LUU_{tag}", build_cots_lm8luu(x_slide, sy * Y_ROD, Z_BOT_PIVOT), C_STEEL, False)

    # --- 2-STAGE COUPLED PANTOGRAPH SCISSOR ARMS & ZERO-CUTTING M8 BOLT SHAFTS ---
    p_bot_fix = (X_FIXED, Z_BOT_PIVOT)
    p_bot_sld = (x_slide, Z_BOT_PIVOT)
    p_mid_fix = (X_FIXED, z_mid)
    p_mid_sld = (x_slide, z_mid)
    p_top_fix = (X_FIXED, z_top)
    p_top_sld = (x_slide, z_top)
    p_s1_ctr  = (X_FIXED + 0.5 * dx, Z_BOT_PIVOT + 0.5 * dz)
    p_s2_ctr  = (X_FIXED + 0.5 * dx, Z_BOT_PIVOT + 1.5 * dz)

    for tag, sy in (("L", -1), ("R", +1)):
        y_in  = (Y_ARM_IN_MIN, Y_ARM_IN_MAX)   if sy > 0 else (-Y_ARM_IN_MAX, -Y_ARM_IN_MIN)
        y_out = (Y_ARM_OUT_MIN, Y_ARM_OUT_MAX) if sy > 0 else (-Y_ARM_OUT_MAX, -Y_ARM_OUT_MIN)
        y_w   = (Y_WASH_MIN, Y_WASH_MAX)       if sy > 0 else (-Y_WASH_MAX, -Y_WASH_MIN)

        # Stage 1 swapped so Bot_Sld arm runs in INNER plane [58..70] straddled by Base Carriage double-shear yoke!
        add(f"08_Arm_S1_Inner_{tag}", build_scissor_arm(p_bot_sld, p_mid_fix, *y_in),  C_ARM, True)
        add(f"08_Arm_S1_Outer_{tag}", build_scissor_arm(p_bot_fix, p_mid_sld, *y_out), C_ARM, True)
        add(f"08_Arm_S2_Outer_{tag}", build_scissor_arm(p_mid_fix, p_top_sld, *y_out), C_ARM, True)
        add(f"08_Arm_S2_Inner_{tag}", build_scissor_arm(p_mid_sld, p_top_fix, *y_in),  C_ARM, True)

        for wname, (wx, wz) in (("S1_Ctr", p_s1_ctr), ("Mid_Fix", p_mid_fix), ("Mid_Sld", p_mid_sld), ("S2_Ctr", p_s2_ctr)):
            add(f"09_Washer_{wname}_{tag}", build_washer_or_spacer(wx, wz, *y_w, od=16.0, id_=8.4), C_WASH, True)

        sp_out_gap = (70.5, 85.0) if sy > 0 else (-85.0, -70.5)
        sp_in_gap  = (56.0, 70.5) if sy > 0 else (-70.5, -56.0)
        # BotSld needs NO inner alignment bushing because Base Drive Carriage outer clevis ear fills [72.0..83.5]!
        add(f"09b_Spacer_BotFix_{tag}", build_washer_or_spacer(*p_bot_fix, *sp_in_gap,  od=14.0, id_=8.4), C_WASH, True)
        add(f"09b_Spacer_TopFix_{tag}", build_washer_or_spacer(*p_top_fix, *sp_out_gap, od=14.0, id_=8.4), C_WASH, True)
        add(f"09b_Spacer_TopSld_{tag}", build_washer_or_spacer(*p_top_sld, *sp_in_gap,  od=14.0, id_=8.4), C_WASH, True)

        # 8x Outer 15.0 mm printed spacers under M8x80 stub-pin bolt heads (keeps 100% smooth shank across arms!)
        sp_stub = (Y_RAIL_OUT, Y_RAIL_OUT + 15.0) if sy > 0 else (-(Y_RAIL_OUT + 15.0), -Y_RAIL_OUT)
        y_bolt_seat = (Y_RAIL_OUT + 16.6) if sy > 0 else -(Y_RAIL_OUT + 16.6)  # 15.0 spacer + 1.6 mm M8 washer
        bdir = -1 if sy > 0 else +1
        for pname, pt in (("BotFix", p_bot_fix), ("BotSld", p_bot_sld), ("TopFix", p_top_fix), ("TopSld", p_top_sld)):
            add(f"09c_OuterSpacer_{pname}_{tag}", build_washer_or_spacer(*pt, *sp_stub, od=16.0, id_=8.4), C_WASH, True)
            add(f"COTS_M8x80_Bolt_{pname}_{tag}", build_cots_m8_bolt_y(*pt, y_bolt_seat, 80.0, direction=bdir), C_STEEL, False)

    # 4x Full-width DIN 931 M8x200 partial-thread cross-shaft bolts (head at -85.1, smooth shank -85.1..+86.9!)
    # + 13.0 mm right spacer (Y=+83.5..+96.5) + M8 washer + M8 Nyloc nut -> ZERO cutting, ZERO E-clips!
    for cname, pt in (("S1_Center", p_s1_ctr), ("Mid_Fixed", p_mid_fix), ("Mid_Slide", p_mid_sld), ("S2_Center", p_s2_ctr)):
        add(f"09d_CrossSpacer_{cname}", build_washer_or_spacer(*pt, Y_ARM_OUT_MAX, Y_ARM_OUT_MAX + 13.0, od=16.0, id_=8.4), C_WASH, True)
        add(f"COTS_M8x200_CrossBolt_{cname}", build_cots_m8_bolt_y(*pt, -(Y_ARM_OUT_MAX + 1.6), 200.0, direction=+1), C_STEEL, False)

    # --- TOP PLATFORM & PASSIVE LINEAR GUIDE ---
    add("10_Top_Platform_Chassis", build_top_platform_chassis(z_top), C_BASE, True)
    add("11_Top_Passive_Carriage", build_top_passive_carriage(x_slide, z_top), C_CARR, True)
    for tag, sy in (("L", -1), ("R", +1)):
        add(f"COTS_Top_Linear_Rod_{tag}", build_cots_rod_x(TOP_ROD_X0, TOP_ROD_X1, sy * Y_ROD, z_top), C_STEEL, False)
        add(f"COTS_Top_LM8LUU_{tag}", build_cots_lm8luu(x_slide, sy * Y_ROD, z_top), C_STEEL, False)

    # --- MOTORIZED LAZY SUSAN ---
    add("12_LS_Bottom_Retainer_Ring", build_ls_bottom_retainer_ring(z_deck_top), C_STRUCT, True)
    add("13_LS_Stator_Housing", build_ls_stator_housing(z_deck_top), C_STRUCT, True)
    add("14_LS_Inner_Spacer_Sleeve", build_ls_inner_spacer(z_deck_top), C_WASH, True)
    add("15_LS_Geared_Rotor_55T", build_ls_geared_rotor(z_deck_top, pan_deg), C_GEAR, True)
    add("16_LS_Axial_Keeper_Plate", build_ls_axial_keeper(z_deck_top, pan_deg), C_CARR, True)
    add("17_Pan_Pinion_15T", build_pan_pinion(z_deck_top, pan_deg), C_GEAR, True)

    add("COTS_6810_Bearing_Lower", build_cots_6810_bearing(z_deck_top - 6.0), C_STEEL, False)
    add("COTS_6810_Bearing_Upper", build_cots_6810_bearing(z_deck_top + 7.0), C_STEEL, False)
    add("COTS_NEMA17_Pan_Stepper", build_cots_nema17_inverted(z_deck_bot), C_MOTOR, False)

    # --- REINFORCED MONITOR NECK & VESA 75/100 BRACKET ---
    add("18_Monitor_Neck_Column", build_monitor_neck(z_ls_top, pan_deg), C_NECK, True)
    add("19_VESA_75_100_Plate", build_vesa_plate(z_ls_top, pan_deg), C_NECK, True)
    if include_monitor:
        add("REF_Monitor_27in_610x360", build_cots_monitor_27in(z_ls_top, pan_deg), C_MON, False)

    return parts


def export_assembly_step(parts_list, out_path, asm_name="Sunflower_RevF"):
    asm = cq.Assembly(name=asm_name)
    for name, wp, (r, g, b), _ in parts_list:
        asm.add(wp, name=name, color=cq.Color(r, g, b, 1.0))
    asm.export(out_path)
    print(f"Exported STEP: {out_path} ({len(parts_list)} parts)")


def export_print_ready_parts(out_dir):
    """
    Export all 25 unique 3D-printable parts individually:
      - Physically rotated so the exact build-plate face lies flat at Z = 0 (+Z = print build direction).
      - Exact print direction & support note embedded in BOTH the filename AND internal STEP PRODUCT name.
      - Generates PRINT_ORIENTATION_GUIDE.md right inside the print parts folder.
    """
    os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        if f.endswith(".step") or f == "PRINT_ORIENTATION_GUIDE.md":
            os.remove(os.path.join(out_dir, f))

    th = math.radians(THETA_LOW_DEG)
    x_slide = X_FIXED + L_ARM * math.cos(th)
    z_top = Z_BOT_PIVOT + 2.0 * L_ARM * math.sin(th)
    z_deck_top = z_top + DECK_CLEAR + DECK_T
    z_ls_top = z_deck_top + LS_H_ABOVE_DECK

    def drop_to_bed(wp):
        bb = wp.val().BoundingBox()
        cx = 0.5 * (bb.xmin + bb.xmax)
        cy = 0.5 * (bb.ymin + bb.ymax)
        return wp.translate((-cx, -cy, -bb.zmin))

    # Tuple: (base_name, qty, wp, rotation, orient_tag, supports_note, bed_face_desc, slicer_tip)
    print_specs = [
        ("01_Base_Plate", 1, build_base_plate(), None,
         "PRINT_FLAT_CRADLE_UP", "NO_SUPPORTS",
         "Bottom face on bed; recessed NEMA 23 motor cradle faces UP (+Z)",
         "4 walls, 35% gyroid; use thin glue stick on PEI; disable front flow-cal line"),
        ("02_NEMA23_Motor_Mount", 1, build_nema23_mount(), ("X", 180),
         "PRINT_UPSIDE_DOWN_BRIDGE_ON_BED", "NO_SUPPORTS",
         "4 mm top tie bridge flat on bed; faceplate & walls grow UP (+Z)",
         "4 walls, 40% gyroid; eliminates 59 mm bridge overhang"),
        ("03_Left_Rod_Support", 1, build_left_rod_support(), None,
         "PRINT_FLAT_UPRIGHT", "NO_SUPPORTS",
         "8 mm bottom bridge flat on bed; dual rod towers grow UP (+Z)",
         "4 walls, 40% gyroid; teardrop rod bores need no supports"),
        ("04_Right_Thrust_Bearing_Block", 1, build_right_thrust_block(), None,
         "PRINT_FLAT_UPRIGHT", "NO_SUPPORTS",
         "Bottom base face flat on bed; teardrop bearing pockets horizontal",
         "4 walls, 45% gyroid; print hot (260C) + low fan (15%) for strong Z thrust wall"),
        ("05_Right_Bearing_End_Cap", 1, build_right_end_cap(), ("Y", 90),
         "PRINT_FLAT_FACE_DOWN", "NO_SUPPORTS",
         "Flat 42x37 mm outer face flat on bed (4 mm tall)",
         "4 walls, 100% solid"),
        ("06_Base_Side_Rail_L", 1, build_base_side_rail(-1), ("X", -90),
         "PRINT_FLAT_INNER_WALL_DOWN", "NO_SUPPORTS",
         "Flat 242x45 mm inner wall on bed; mounting lugs grow UP (+Z); slot is vertical XY cut",
         "4 walls, 40% gyroid; continuous XY fibers wrap around pivot bore & 72 mm slot!"),
        ("06_Base_Side_Rail_R", 1, build_base_side_rail(+1), ("X", 90),
         "PRINT_FLAT_INNER_WALL_DOWN", "NO_SUPPORTS",
         "Flat 242x45 mm inner wall on bed; mounting lugs grow UP (+Z); slot is vertical XY cut",
         "4 walls, 40% gyroid; continuous XY fibers wrap around pivot bore & 72 mm slot!"),
        ("06b_Fixed_Pivot_Inner_Block", 2, build_fixed_pivot_inner_block(+1), ("X", -90),
         "PRINT_FLAT_OUTER_WALL_DOWN", "NO_SUPPORTS",
         "Flat 32x45 mm outer wall on bed; M5 nut slots open UP (+Z); pivot bore vertical XY",
         "4 walls, 40% gyroid; continuous XY fibers around fixed pivot bore"),
        ("07_Base_Drive_Carriage", 1, build_base_drive_carriage(x_slide), None,
         "PRINT_FLAT_UPRIGHT", "NO_SUPPORTS",
         "Flush 159x46 mm bottom yoke flat on bed; double-shear clevis ears grow UP (+Z)",
         "4 walls, 45% gyroid; teardrop LM8LUU & pin bores print cleanly w/ zero supports"),
        ("08_Scissor_Arm_180mm", 8, build_scissor_arm((0, 0), (L_ARM, 0), 0, ARM_T), ("X", 90),
         "PRINT_FLAT_ON_SIDE", "NO_SUPPORTS",
         "Flat 210x30 mm arm face on bed (12 mm tall); all 3 pivot bores vertical XY",
         "4-5 walls, 40% gyroid; hand-ream Ø8.2 bores w/ 8mm drill + PTFE dry lube"),
        ("09_Spacer_Washer_1.5mm", 8, build_washer_or_spacer(0, 0, 0, 1.5, od=16.0, id_=8.4), ("X", 90),
         "PRINT_FLAT_RING_PLAIN_PETG_OR_NYLON", "NO_SUPPORTS",
         "Flat ring on bed (1.5 mm tall)",
         "Print in PLAIN PETG/PLA (or buy M8x16x1.5 nylon washers) to avoid CF-on-CF wear"),
        ("09b_Alignment_Bushing_14.5mm", 6, build_washer_or_spacer(0, 0, 0, 14.5, od=14.0, id_=8.4), ("X", 90),
         "PRINT_UPRIGHT_END_DOWN", "NO_SUPPORTS",
         "Flat Ø14 mm end on bed (14.5 mm tall); bore vertical XY",
         "3 walls, 100% solid (6x needed: BotFix, TopFix, TopSld; BotSld uses carriage yoke!)"),
        ("09c_StubPin_Outer_Spacer_15.0mm", 8, build_washer_or_spacer(0, 0, 0, 15.0, od=16.0, id_=8.4), ("X", 90),
         "PRINT_UPRIGHT_END_DOWN", "NO_SUPPORTS",
         "Flat Ø16 mm end on bed (15.0 mm tall); bore vertical XY",
         "4 walls, 100% solid (8x needed under M8x80 bolt heads outside rails -> zero cutting!)"),
        ("09d_CrossShaft_Spacer_13.0mm", 4, build_washer_or_spacer(0, 0, 0, 13.0, od=16.0, id_=8.4), ("X", 90),
         "PRINT_UPRIGHT_END_DOWN", "NO_SUPPORTS",
         "Flat Ø16 mm end on bed (13.0 mm tall); bore vertical XY",
         "4 walls, 100% solid (4x needed on right end of M8x200 cross-shafts before M8 Nyloc nut!)"),
        ("10_Top_Platform_Chassis", 1, build_top_platform_chassis(z_top), ("X", 180),
         "PRINT_UPSIDE_DOWN_DECK_ON_BED", "NO_SUPPORTS",
         "Flat 246x204 mm top deck on bed; rails, rod bosses & Ø85.5 pocket grow UP (+Z)",
         "4 walls, 35% gyroid; zero supports needed when printed upside down!"),
        ("11_Top_Passive_Carriage", 1, build_top_passive_carriage(x_slide, z_top), None,
         "PRINT_UPRIGHT", "TREE_SUPPORT_BRIDGE",
         "Reinforced 22x26 mm sleeves flat on bed; 34 mm center bridge elevated 7 mm",
         "4 walls, 40% gyroid; enable Tree Support (buildplate only) under center bridge"),
        ("12_LS_Bottom_Retainer_Ring", 1, build_ls_bottom_retainer_ring(z_deck_top), None,
         "PRINT_FLAT_RING", "NO_SUPPORTS",
         "Flat Ø85 mm ring on bed (4 mm tall)",
         "4 walls, 100% solid"),
        ("13_LS_Stator_Housing", 1, build_ls_stator_housing(z_deck_top), None,
         "PRINT_FLAT_NUT_POCKETS_UP", "NO_SUPPORTS",
         "Bottom face on bed; upper 6810 pocket & 6x tangential M4 nut pockets face UP (+Z)",
         "4 walls, 40% gyroid; print this FIRST to verify 6810-2RS hand-press fit!"),
        ("14_LS_Inner_Spacer_Sleeve", 1, build_ls_inner_spacer(z_deck_top), None,
         "PRINT_FLAT_RING", "NO_SUPPORTS",
         "Flat Ø55.5 mm ring on bed (6 mm tall)",
         "4 walls, 100% solid"),
        ("15_LS_Geared_Rotor_55T", 1, build_ls_geared_rotor(z_deck_top), ("X", 180),
         "PRINT_UPSIDE_DOWN_DISC_ON_BED", "NO_SUPPORTS",
         "Flat Ø104 mm top disc on bed; 55T gear teeth, shaft & M5 nut pockets grow UP (+Z)",
         "Arachne ON, 0.18-0.20 mm layer height, 40-60 mm/s outer wall, 4 walls, 40% gyroid"),
        ("16_LS_Axial_Keeper_Plate", 1, build_ls_axial_keeper(z_deck_top), None,
         "PRINT_FLAT_RING", "NO_SUPPORTS",
         "Flat Ø56.5 mm ring on bed (4 mm tall)",
         "4 walls, 100% solid; install 4x M4x35 + M4 washers for zero-wobble bearing preload"),
        ("17_Pan_Pinion_15T", 1, build_pan_pinion(z_deck_top), ("X", 180),
         "PRINT_UPSIDE_DOWN_GEAR_ON_BED", "NO_SUPPORTS",
         "Wide Ø34 mm 15T gear face flat on bed; narrower Ø21 mm hub & M3 nut slot grow UP (+Z)",
         "Arachne ON, 0.18-0.20 mm layer height, 40 mm/s outer wall, 100% infill"),
        ("18_Monitor_Neck_Column", 1, build_monitor_neck(z_ls_top), ("Y", 90),
         "PRINT_ON_SIDE", "TREE_SUPPORTS",
         "Laid ON ITS SIDE for continuous XY fibers from base flange to 5-height VESA spine!",
         "4 walls, 40% gyroid; Tree Supports (buildplate only); drop in 2x pre-cut M6x200 SHCS!"),
        ("19_VESA_75_100_Plate", 1, build_vesa_plate(z_ls_top), ("X", 90),
         "PRINT_FLAT_CBORES_UP", "NO_SUPPORTS",
         "Flat 130x130 mm back face on bed; 4x M5x20 counterbores face UP (+Z)",
         "4 walls, 45% gyroid; fits BOTH VESA 75/100 at all 5 neck height positions (-60..+20 mm)!"),
        ("20_Desk_C_Clamp_Bracket", 2, build_desk_c_clamp(0.0), ("Y", 90),
         "PRINT_FLAT_ON_SIDE", "NO_SUPPORTS",
         "Flat 96x56 mm C-profile side on bed (34 mm tall); continuous XY C-frame fibers!",
         "5 walls, 45% gyroid; R6 inner fillet resists cracks; fits 10-48 mm desks w/ pad"),
        ("21_Clamp_Thumb_Knob_M10", 2, build_clamp_thumb_knob(0.0), ("X", 180),
         "PRINT_UPSIDE_DOWN_HEX_SOCKET_UP", "NO_SUPPORTS",
         "Flat top face of knob on bed; M10 hex bolt-head socket faces UP (+Z)",
         "4 walls, 35% gyroid; press M10x70 hex bolt head straight into socket"),
        ("22_Clamp_Pressure_Pad_M10", 2, build_clamp_pressure_pad(0.0), ("X", 180),
         "PRINT_UPSIDE_DOWN_POCKET_UP", "NO_SUPPORTS",
         "Flat desk-contact face on bed; Ø11 mm swivel bolt-tip pocket faces UP (+Z)",
         "4 walls, 40% gyroid; rests loosely on top of M10 bolt tip"),
    ]

    print("\n=== BAMBU LAB A1 PRINT BED CHECK & ORIENTED EXPORT (Z=0 IS BUILD PLATE, +Z IS PRINT UP) ===")
    all_fit = True
    md_lines = [
        "# Sunflower RevF v5 — 3D Print Orientation Guide (Bambu Lab A1, 0.6 mm PETG-CF, Zero-Cut Edition)",
        "",
        "**Every `.step` file in this folder is ALREADY physically pre-rotated so that `Z = 0` is the Bambu Lab A1 build plate and `+Z` is the print build direction.**",
        "Just drag and drop each file into Bambu Studio — **do NOT rotate them**!",
        "",
        "- **25 of 27 parts print with ZERO supports.**",
        "- Only `11_Top_Passive_Carriage` (6 mm under-bridge) and `18_Monitor_Neck_Column` (flange step, printed on its side for 3× higher bending strength) need buildplate-only Tree Supports.",
        "- Global Bambu Studio settings for `0.6 mm` Hardened Steel Nozzle + PETG-CF: **Arachne wall generator**, `255–265°C` nozzle, `75–80°C` Textured PEI + thin glue stick, `10–30%` cooling (`0%` first 3 layers), external spool holder (no AMS Lite), dry filament (`65°C`, 6–8 hrs).",
        "",
        "| # | STEP File (Drag & Drop As-Is) | Qty | Oriented Size `X × Y × Z` (mm) | Supports | What Sits on Bed (`Z=0`) / `+Z` Build Direction | Slicer Tip |",
        "|---|---|---|---|---|---|---|",
    ]

    for idx, (bname, qty, wp, rot, otag, sup, bdesc, stip) in enumerate(print_specs, 1):
        if rot is not None:
            axis_name, deg = rot
            axis = {"X": (1, 0, 0), "Y": (0, 1, 0), "Z": (0, 0, 1)}[axis_name]
            wp = wp.rotate((0, 0, 0), axis, deg)
        wp = drop_to_bed(wp)
        bb = wp.val().BoundingBox()
        dx, dy, dz = bb.xmax - bb.xmin, bb.ymax - bb.ymin, bb.zmax - bb.zmin
        fits = (dx <= 248.0 and dy <= 248.0 and dz <= 248.0)
        if not fits:
            all_fit = False
        fname = f"{bname}_x{qty}__{otag}_{sup}"
        step_path = os.path.join(out_dir, f"{fname}.step")
        # Export via cq.Assembly(wp, name=fname) so the STEP file's internal PRODUCT name carries the print direction!
        part_asm = cq.Assembly(wp, name=fname)
        part_asm.export(step_path)

        st = "FITS A1 SAFE" if fits else "CHECK SIZE!"
        print(f"  {fname:<68}: {dx:>5.1f}x{dy:>5.1f}x{dz:>5.1f} [{st}]")
        md_lines.append(
            f"| {idx:02d} | `{fname}.step` | **{qty}×** | `{dx:.1f} × {dy:.1f} × {dz:.1f}` | **{sup.replace('_', ' ')}** | {bdesc} | {stip} |"
        )

    guide_path = os.path.join(out_dir, "PRINT_ORIENTATION_GUIDE.md")
    with open(guide_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")
    print(f"Wrote {guide_path}")
    print(f"ALL {len(print_specs)} PRINTABLE PARTS FIT BAMBU LAB A1 SAFELY? {all_fit}")


if __name__ == "__main__":
    ws = r"c:\Users\vaibh\OneDrive\Desktop\Sunflower"

    print("Building Sunflower RevF v5 (Zero-Cut / Zero-Dremel / 5-Pos VESA) LOW assembly (VESA Z=388.1 mm default)...")
    parts_low = build_sunflower_assembly(THETA_LOW_DEG, pan_deg=0.0, include_monitor=True, include_clamps=True)
    export_assembly_step(parts_low, os.path.join(ws, "Sunflower_RevF_LOW.step"), "Sunflower_RevF_LOW")

    print("Building Sunflower RevF v5 HIGH assembly (VESA Z=572.9 mm default)...")
    parts_high = build_sunflower_assembly(THETA_HIGH_DEG, pan_deg=0.0, include_monitor=True, include_clamps=True)
    export_assembly_step(parts_high, os.path.join(ws, "Sunflower_RevF_HIGH.step"), "Sunflower_RevF_HIGH")

    print("Building combined LOW + HIGH comparison assembly...")
    parts_low_shift  = build_sunflower_assembly(THETA_LOW_DEG,  pan_deg=0.0, include_monitor=True, include_clamps=True, x_offset=-360.0, prefix="LOW_")
    parts_high_shift = build_sunflower_assembly(THETA_HIGH_DEG, pan_deg=0.0, include_monitor=True, include_clamps=True, x_offset=+360.0, prefix="HIGH_")
    export_assembly_step(parts_low_shift + parts_high_shift, os.path.join(ws, "Sunflower_RevF_Assembly_LOW_HIGH.step"), "Sunflower_RevF_LOW_HIGH")

    print("Exporting all 27 individual print-ready STEP parts...")
    export_print_ready_parts(os.path.join(ws, "Sunflower_RevF_Print_Parts"))
    print("\nDONE! All RevF v5 Zero-Cut STEP files generated successfully.")
