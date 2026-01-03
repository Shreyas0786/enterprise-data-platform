from pathlib import Path

def create_sample_docs():
    """Create sample engineering documentation as text files"""
    
    docs_dir = Path(__file__).parent.parent.parent / "data" / "documents"
    docs_dir.mkdir(parents=True, exist_ok=True)
    
    # Document 1: Equipment Manual
    doc1 = """
EQUIPMENT MANUAL - CNC LATHE MODEL L-500

SAFETY PROCEDURES:
1. Always wear safety glasses when operating the machine
2. Ensure workpiece is securely clamped before starting
3. Keep hands away from rotating parts
4. Emergency stop button is located on the right side of control panel

STARTUP PROCEDURE:
1. Check hydraulic oil level (minimum 75%)
2. Power on main control panel
3. Run machine warm-up cycle for 10 minutes
4. Verify spindle rotation in both directions
5. Check coolant flow

COMMON ISSUES:
- Vibration during operation: Check tool holder tightness, inspect bearings
- Inconsistent dimensions: Calibrate tool offsets, check for thermal expansion
- Hydraulic pressure low: Check oil level, inspect pump, replace filters

MAINTENANCE SCHEDULE:
- Daily: Clean machine, check coolant level
- Weekly: Lubricate guide ways, check hydraulic pressure
- Monthly: Replace coolant, inspect belts and bearings
- Quarterly: Full calibration, replace hydraulic filters
"""
    
    # Document 2: Troubleshooting Guide
    doc2 = """
TROUBLESHOOTING GUIDE - PRODUCTION LINE ISSUES

PROBLEM: Machine won't start
POSSIBLE CAUSES:
1. Emergency stop activated - Check all E-stop buttons
2. Hydraulic pressure low - Check oil level and pump operation
3. Interlock sensors triggered - Verify all guards are closed
4. Control power supply issue - Check circuit breakers

PROBLEM: Poor surface finish
POSSIBLE CAUSES:
1. Cutting tool worn - Replace cutting insert
2. Spindle speed too high or low - Adjust RPM per material specification
3. Coolant contaminated - Replace coolant, clean reservoir
4. Machine vibration - Check foundation bolts, balance workpiece

PROBLEM: Dimensional inaccuracy
POSSIBLE CAUSES:
1. Thermal expansion - Allow warm-up period before production
2. Tool wear - Measure tool offsets, replace if needed
3. Workpiece material inconsistency - Verify material certification
4. Machine calibration drift - Perform full calibration check

EMERGENCY CONTACTS:
- Plant Maintenance: ext 4500
- Equipment Vendor Support: 1-800-555-MACH
- Safety Manager: ext 4100
"""
    
    # Document 3: Quality Standards
    doc3 = """
QUALITY CONTROL STANDARDS - PRODUCT LINE A

INSPECTION FREQUENCY:
- First piece inspection: Mandatory for every new setup
- In-process inspection: Every 25 pieces or hourly, whichever comes first
- Final inspection: 100% visual, 10% dimensional

CRITICAL DIMENSIONS:
- Outer diameter: 50.00mm ± 0.05mm
- Inner diameter: 30.00mm ± 0.03mm
- Length: 100.00mm ± 0.10mm
- Surface finish: Ra 1.6 maximum

MEASUREMENT TOOLS:
- Micrometers (0-25mm, 25-50mm ranges)
- Bore gauges for internal dimensions
- Surface roughness tester
- All tools must be calibrated monthly

DEFECT CATEGORIES:
- Critical: Affects fit, form, or function - Reject immediately
- Major: Cosmetic issues affecting customer perception - Rework if possible
- Minor: Does not affect functionality - Document only

NON-CONFORMANCE PROCEDURE:
1. Tag defective parts with red label
2. Move to quarantine area
3. Document in quality system (Form QC-101)
4. Notify supervisor and quality manager
5. Initiate corrective action if trend detected
"""
    
    # Write documents
    (docs_dir / "equipment_manual_cnc_lathe.txt").write_text(doc1)
    (docs_dir / "troubleshooting_guide.txt").write_text(doc2)
    (docs_dir / "quality_standards.txt").write_text(doc3)
    
    print(f"✅ Created 3 sample documents in {docs_dir}")

if __name__ == "__main__":
    create_sample_docs()