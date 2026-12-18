"""Sample catalogue for KakaniMart.com. Every product here is a SAMPLE listing: names are generic,
brands are shown as 'Sample brand', prices are indicative and are never presented as live stock."""
import random

# slug, name, icon, colour, [(sub slug, sub name, [(product base name, unit, base price, specs dict)])]
CATS = [
    ("power-tools", "Power Tools", "🛠️", "#e0f2fe", [
        ("drills", "Drills and Drivers", [("Cordless Drill Driver", "piece", 4200, {"Voltage": ["12V", "18V", "20V"], "Chuck size": ["10 mm", "13 mm"]}),
                                          ("Impact Drill", "piece", 2900, {"Power": ["550 W", "650 W", "750 W"], "Chuck size": ["13 mm"]}),
                                          ("Rotary Hammer", "piece", 6800, {"Power": ["800 W", "1050 W"], "Chuck": ["SDS Plus"]})]),
        ("grinders", "Angle Grinders", [("Angle Grinder", "piece", 2400, {"Disc size": ["100 mm", "125 mm"], "Power": ["720 W", "850 W", "1200 W"]}),
                                        ("Die Grinder", "piece", 3600, {"Collet": ["6 mm"], "Power": ["400 W", "500 W"]})]),
        ("saws", "Saws and Cutters", [("Circular Saw", "piece", 5400, {"Blade": ["185 mm", "235 mm"], "Power": ["1200 W", "2000 W"]}),
                                      ("Jigsaw", "piece", 3300, {"Power": ["450 W", "650 W"], "Stroke": ["20 mm", "26 mm"]}),
                                      ("Marble Cutter", "piece", 3100, {"Blade": ["110 mm", "125 mm"], "Power": ["1200 W", "1400 W"]})]),
        ("blowers", "Blowers and Heat Guns", [("Electric Air Blower", "piece", 1650, {"Power": ["500 W", "600 W"]}),
                                              ("Heat Gun", "piece", 1900, {"Power": ["1800 W", "2000 W"], "Temperature": ["50–600 °C"]})]),
    ]),
    ("hand-tools", "Hand Tools", "🔧", "#fef3c7", [
        ("spanners", "Spanners and Wrenches", [("Combination Spanner Set", "set", 950, {"Pieces": ["8", "12", "14"], "Material": ["Chrome vanadium"]}),
                                               ("Adjustable Wrench", "piece", 420, {"Length": ["200 mm", "250 mm", "300 mm"]}),
                                               ("Pipe Wrench", "piece", 680, {"Length": ["250 mm", "350 mm", "450 mm"]})]),
        ("screwdrivers", "Screwdrivers", [("Screwdriver Set", "set", 520, {"Pieces": ["6", "10", "32"]}),
                                          ("Insulated Screwdriver", "piece", 210, {"Rating": ["1000 V"], "Tip": ["Flat", "Phillips"]})]),
        ("pliers", "Pliers and Cutters", [("Combination Plier", "piece", 360, {"Length": ["160 mm", "200 mm"]}),
                                          ("Wire Stripper", "piece", 330, {"Range": ["0.5–6 mm²"]}),
                                          ("Bolt Cutter", "piece", 1250, {"Length": ["300 mm", "450 mm", "600 mm"]})]),
        ("tool-kits", "Tool Kits", [("Household Tool Kit", "kit", 1450, {"Pieces": ["40", "65", "108"]}),
                                    ("Socket Set", "set", 1850, {"Drive": ["1/4\"", "1/2\""], "Pieces": ["24", "46"]})]),
    ]),
    ("safety", "Safety and PPE", "🦺", "#dcfce7", [
        ("helmets", "Safety Helmets", [("Industrial Safety Helmet", "piece", 260, {"Colour": ["Yellow", "White", "Blue"], "Suspension": ["Ratchet", "Pin lock"]})]),
        ("shoes", "Safety Shoes", [("Steel Toe Safety Shoe", "pair", 980, {"Size": ["7", "8", "9", "10"], "Sole": ["PU", "Rubber"]}),
                                   ("Gumboot", "pair", 620, {"Size": ["7", "8", "9", "10"]})]),
        ("gloves", "Hand Protection", [("Cut-Resistant Gloves", "pair", 240, {"Level": ["A3", "A5"]}),
                                       ("Nitrile Disposable Gloves", "box of 100", 520, {"Size": ["M", "L"]}),
                                       ("Electrical Insulating Gloves", "pair", 1350, {"Class": ["00", "0"]})]),
        ("respiratory", "Masks and Respirators", [("N95 Respirator Mask", "pack of 20", 640, {"Valve": ["With valve", "Without valve"]}),
                                                  ("Half-Face Respirator", "piece", 1150, {"Filter": ["Organic vapour", "Particulate"]})]),
        ("vests", "Reflective Jackets", [("Reflective Safety Jacket", "piece", 180, {"Colour": ["Orange", "Lime"]})]),
    ]),
    ("electricals", "Electricals", "💡", "#ede9fe", [
        ("wires", "Wires and Cables", [("FR PVC House Wire", "coil of 90 m", 1650, {"Size": ["1 sq mm", "1.5 sq mm", "2.5 sq mm", "4 sq mm"]}),
                                       ("Armoured Cable", "metre", 210, {"Cores": ["2", "3", "4"], "Size": ["4 sq mm", "6 sq mm"]})]),
        ("switchgear", "MCBs and Switchgear", [("MCB", "piece", 190, {"Rating": ["6 A", "16 A", "32 A"], "Poles": ["SP", "DP"]}),
                                               ("RCCB", "piece", 1650, {"Rating": ["25 A", "40 A", "63 A"], "Sensitivity": ["30 mA"]}),
                                               ("Distribution Board", "piece", 1100, {"Ways": ["4", "8", "12"]})]),
        ("lighting", "LED Lighting", [("LED Batten", "piece", 260, {"Power": ["20 W", "36 W"]}),
                                      ("LED Flood Light", "piece", 1250, {"Power": ["50 W", "100 W", "200 W"]}),
                                      ("LED High Bay", "piece", 3400, {"Power": ["100 W", "150 W"]})]),
        ("switches", "Switches and Sockets", [("Modular Switch", "pack of 10", 320, {"Rating": ["6 A", "16 A"]}),
                                              ("Industrial Socket", "piece", 540, {"Rating": ["16 A", "32 A"], "Pins": ["3", "5"]})]),
    ]),
    ("pumps", "Pumps and Motors", "⚙️", "#fee2e2", [
        ("water-pumps", "Water Pumps", [("Self-Priming Monoblock Pump", "piece", 4800, {"Power": ["0.5 HP", "1 HP"]}),
                                        ("Submersible Pump", "piece", 11800, {"Power": ["1 HP", "1.5 HP", "2 HP"], "Bore": ["4 inch", "6 inch"]})]),
        ("motors", "Electric Motors", [("Three-Phase Induction Motor", "piece", 9800, {"Power": ["1 HP", "2 HP", "5 HP"], "Speed": ["1440 RPM", "2880 RPM"]}),
                                       ("Single-Phase Motor", "piece", 6400, {"Power": ["0.5 HP", "1 HP"]})]),
        ("pressure", "Pressure Pumps", [("Pressure Booster Pump", "piece", 7200, {"Power": ["0.5 HP", "1 HP"]})]),
    ]),
    ("plumbing", "Plumbing and Sanitary", "🚰", "#cffafe", [
        ("pipes", "Pipes and Fittings", [("CPVC Pipe", "length of 3 m", 290, {"Size": ["1/2 inch", "3/4 inch", "1 inch"]}),
                                         ("PVC Elbow", "pack of 10", 140, {"Size": ["1/2 inch", "1 inch"]}),
                                         ("GI Pipe", "length of 6 m", 1650, {"Size": ["1/2 inch", "1 inch"], "Class": ["Medium"]})]),
        ("valves", "Valves", [("Brass Ball Valve", "piece", 420, {"Size": ["1/2 inch", "3/4 inch", "1 inch"]}),
                              ("Gate Valve", "piece", 760, {"Size": ["1 inch", "2 inch"]})]),
        ("bath", "Bath Fittings", [("Wall Mixer", "piece", 2600, {"Finish": ["Chrome"]}),
                                   ("Overhead Shower", "piece", 1400, {"Size": ["6 inch", "8 inch"]})]),
    ]),
    ("office", "Office Supplies", "📎", "#fce7f3", [
        ("paper", "Paper and Notebooks", [("A4 Copier Paper", "ream of 500", 290, {"GSM": ["70", "75", "80"]}),
                                          ("Spiral Notebook", "pack of 6", 330, {"Pages": ["160", "200"]})]),
        ("stationery", "Stationery", [("Ball Pen", "box of 50", 320, {"Ink": ["Blue", "Black"]}),
                                      ("Stapler", "piece", 240, {"Capacity": ["20 sheets", "40 sheets"]}),
                                      ("Whiteboard Marker", "box of 10", 260, {"Colour": ["Assorted"]})]),
        ("furniture", "Office Furniture", [("Ergonomic Office Chair", "piece", 6400, {"Back": ["Mesh", "Leather"]}),
                                           ("Steel Storage Cabinet", "piece", 9800, {"Shelves": ["3", "4"]})]),
    ]),
    ("cleaning", "Cleaning and Housekeeping", "🧹", "#f1f5f9", [
        ("chemicals", "Cleaning Chemicals", [("Floor Cleaner", "can of 5 L", 520, {"Fragrance": ["Lemon", "Floral"]}),
                                             ("Hand Wash", "can of 5 L", 640, {"Type": ["Liquid"]})]),
        ("equipment", "Cleaning Equipment", [("Wet and Dry Vacuum Cleaner", "piece", 8800, {"Capacity": ["20 L", "30 L"]}),
                                             ("Floor Scrubber", "piece", 38500, {"Width": ["430 mm"]}),
                                             ("Mop Trolley", "piece", 3900, {"Buckets": ["Single", "Double"]})]),
        ("tissue", "Tissue and Dispensers", [("Hand Towel Tissue", "case of 20", 1250, {"Ply": ["1", "2"]})]),
    ]),
    ("material-handling", "Material Handling", "🏗️", "#ffedd5", [
        ("trolleys", "Trolleys", [("Platform Trolley", "piece", 4200, {"Capacity": ["150 kg", "300 kg"]}),
                                  ("Hand Pallet Truck", "piece", 16500, {"Capacity": ["2.5 t", "3 t"]})]),
        ("lifting", "Lifting Equipment", [("Chain Pulley Block", "piece", 5200, {"Capacity": ["1 t", "2 t", "3 t"]}),
                                          ("Polyester Lifting Sling", "piece", 620, {"Capacity": ["1 t", "2 t"], "Length": ["2 m", "3 m"]})]),
        ("storage", "Racks and Storage", [("Slotted Angle Rack", "piece", 5800, {"Shelves": ["4", "5"]}),
                                          ("Plastic Storage Bin", "pack of 6", 1450, {"Size": ["Small", "Medium"]})]),
    ]),
    ("packaging", "Packaging", "📦", "#fef9c3", [
        ("boxes", "Corrugated Boxes", [("Corrugated Box 3 Ply", "pack of 50", 950, {"Size": ["10x8x6 in", "12x10x8 in"]}),
                                       ("Corrugated Box 5 Ply", "pack of 25", 1150, {"Size": ["16x12x10 in", "18x14x12 in"]})]),
        ("tapes", "Tapes", [("BOPP Packing Tape", "pack of 6", 340, {"Width": ["48 mm", "72 mm"]})]),
        ("wraps", "Wraps and Fillers", [("Stretch Film Roll", "roll", 720, {"Width": ["18 inch"], "Micron": ["23"]}),
                                        ("Bubble Wrap Roll", "roll", 880, {"Width": ["1 m"], "Length": ["50 m", "100 m"]})]),
    ]),
    ("lab", "Lab and Testing", "🔬", "#e0e7ff", [
        ("meters", "Multimeters and Testers", [("Digital Multimeter", "piece", 1250, {"Type": ["Auto range", "Manual range"]}),
                                               ("Clamp Meter", "piece", 2400, {"Range": ["400 A", "1000 A"]}),
                                               ("Insulation Tester", "piece", 7800, {"Voltage": ["500 V", "1 kV"]})]),
        ("measuring", "Measuring Tools", [("Digital Vernier Caliper", "piece", 1350, {"Range": ["150 mm", "200 mm"]}),
                                          ("Measuring Tape", "piece", 190, {"Length": ["5 m", "8 m"]}),
                                          ("Laser Distance Meter", "piece", 2900, {"Range": ["40 m", "60 m"]})]),
    ]),
    ("hvac", "Fans and Cooling", "🌀", "#dbeafe", [
        ("fans", "Industrial Fans", [("Pedestal Fan", "piece", 3900, {"Sweep": ["450 mm", "600 mm"]}),
                                     ("Exhaust Fan", "piece", 2200, {"Sweep": ["300 mm", "450 mm"]}),
                                     ("Wall Mounted Fan", "piece", 3300, {"Sweep": ["450 mm", "600 mm"]})]),
        ("coolers", "Air Coolers", [("Industrial Air Cooler", "piece", 14500, {"Tank": ["70 L", "120 L"]})]),
    ]),
    ("welding", "Welding", "🔥", "#ffe4e6", [
        ("machines", "Welding Machines", [("Inverter ARC Welding Machine", "piece", 7800, {"Current": ["200 A", "250 A", "300 A"], "Phase": ["Single", "Three"]}),
                                          ("MIG Welding Machine", "piece", 28500, {"Current": ["200 A", "250 A"]})]),
        ("consumables", "Welding Consumables", [("Welding Electrode", "pack of 5 kg", 980, {"Size": ["2.5 mm", "3.15 mm", "4 mm"]}),
                                                ("MIG Wire", "spool of 15 kg", 2400, {"Size": ["0.8 mm", "1.2 mm"]})]),
        ("welding-ppe", "Welding Safety", [("Auto-Darkening Welding Helmet", "piece", 1850, {"Shade": ["9–13"]}),
                                           ("Leather Welding Gloves", "pair", 290, {"Length": ["14 inch", "16 inch"]})]),
    ]),
    ("agriculture", "Agriculture and Garden", "🌾", "#ecfccb", [
        ("sprayers", "Sprayers", [("Battery Knapsack Sprayer", "piece", 2600, {"Tank": ["12 L", "16 L", "20 L"]}),
                                  ("Manual Sprayer", "piece", 1150, {"Tank": ["8 L", "16 L"]})]),
        ("garden-tools", "Garden Tools", [("Hedge Shear", "piece", 520, {"Blade": ["8 inch", "10 inch"]}),
                                          ("Garden Hose", "roll", 1350, {"Size": ["1/2 inch", "3/4 inch"], "Length": ["15 m", "30 m"]}),
                                          ("Brush Cutter", "piece", 9800, {"Engine": ["43 cc", "52 cc"]})]),
        ("irrigation", "Irrigation", [("Drip Irrigation Kit", "kit", 2900, {"Coverage": ["100 plants", "250 plants"]})]),
    ]),
    ("automotive", "Automotive Tools", "🚗", "#e2e8f0", [
        ("garage", "Garage Equipment", [("Hydraulic Floor Jack", "piece", 4600, {"Capacity": ["2 t", "3 t"]}),
                                        ("Air Compressor", "piece", 13500, {"Tank": ["24 L", "50 L", "100 L"]}),
                                        ("Car Pressure Washer", "piece", 7200, {"Pressure": ["120 bar", "150 bar"]})]),
        ("auto-care", "Car Care", [("Tyre Inflator", "piece", 1900, {"Type": ["Digital", "Analog"]}),
                                   ("Battery Charger", "piece", 2700, {"Output": ["6 A", "10 A"]})]),
    ]),
    ("pantry", "Office Pantry", "☕", "#fef3c7", [
        ("beverages", "Tea and Coffee", [("Instant Coffee", "jar of 200 g", 520, {"Type": ["Classic", "Strong"]}),
                                         ("Tea Bags", "box of 100", 380, {"Type": ["Green", "Black"]})]),
        ("disposables", "Disposables", [("Paper Cups", "pack of 100", 160, {"Size": ["150 ml", "250 ml"]}),
                                        ("Tissue Napkins", "pack of 100", 120, {"Ply": ["1", "2"]})]),
        ("appliances", "Pantry Appliances", [("Water Dispenser", "piece", 7800, {"Type": ["Hot and cold", "Normal and cold"]}),
                                             ("Microwave Oven", "piece", 8900, {"Capacity": ["20 L", "25 L"]})]),
    ]),
]

INDUSTRIES = [("Manufacturing", "🏭"), ("Construction", "🏗️"), ("Hospitals", "🏥"), ("Hotels and Restaurants", "🏨"),
              ("Offices", "🏢"), ("Warehousing", "📦"), ("Schools and Colleges", "🏫"), ("Agriculture", "🌾")]


def slug(s):
    import re
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def products():
    """Deterministic SAMPLE products: up to 5 variants per base product."""
    rnd = random.Random(42)
    out, n = [], 0
    for cs, cn, ic, col, subs in CATS:
        for ss, sn, bases in subs:
            for bname, unit, price, specs in bases:
                keys = list(specs)
                combos = [{}]
                for k in keys:
                    combos = [dict(c, **{k: v}) for c in combos for v in specs[k]]
                rnd.shuffle(combos)
                for c in combos[:8]:
                    n += 1
                    lead = next((c[k] for k in keys if len(specs[k]) > 1), "")
                    name = f"{bname} {lead}".strip()
                    bump = 1 + 0.12 * sum(specs[k].index(c[k]) for k in keys)
                    p = int(round(price * bump * rnd.uniform(0.95, 1.08), -1))
                    mrp = int(round(p * rnd.uniform(1.12, 1.45), -1))
                    pid = f"KM{n:04d}"
                    out.append({"base": bname, "id": pid, "slug": f"{slug(name)}-{pid.lower()}", "name": name, "cat": cs, "catName": cn, "sub": ss, "subName": sn,
                                "icon": ic, "col": col, "unit": unit, "price": p, "mrp": mrp, "off": round(100 * (mrp - p) / mrp),
                                "moq": 1 if p > 1500 else rnd.choice([1, 5, 10]), "specs": c, "gst": 18})
    return out
