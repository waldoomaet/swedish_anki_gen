import sys
import csv
import shutil
from pathlib import Path
from pyexcel_ods3 import get_data

def export_ods_to_csv(ods_path: Path) -> Path:
    """
    Export every sheet in a LibreOffice Calc (.ods) spreadsheet
    as a separate CSV file named after the sheet.

    Returns the output dir where the csv
    """
    if not ods_path.is_file():
        print(f"Error: File not found - {ods_path}")
        sys.exit(1)

    output_dir = Path(ods_path.stem + "_csv")

    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(exist_ok=True)

    print(f"Reading ODS file: {ods_path}")
    data = get_data(str(ods_path))

    for sheet_name, rows in data.items():
        # Sanitize filename (avoid forbidden characters)
        safe_name = "".join(c for c in sheet_name if c.isalnum()
                            or c in (' ', '_', '-')).strip()
        csv_path = output_dir / f"{safe_name}.csv"
        print(f"  → Exporting sheet '{sheet_name}' to '{csv_path}'")
        with open(csv_path, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            for row in rows:
                writer.writerow(row)
    print(f"\nExport complete! CSV files saved in: {output_dir}")
    return output_dir