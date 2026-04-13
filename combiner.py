import csv
from pathlib import Path
from utils.logger import get_logger

logger = get_logger(__name__)


def combine_csv(
    input_data="data", output_dir="output", output_file="combined_leads.csv"
):
    all_data = []
    seen = set()

    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)

    files = []

    # Handle list of files
    if isinstance(input_data, list):
        for file in input_data:
            path = Path(file)
            if path.exists():
                files.append(path)
            else:
                logger.warning(f"File not found: {file}")

    # Handle directory
    else:
        input_path = Path(input_data)
        if not input_path.exists():
            logger.error(f"Input directory '{input_data}' does not exist.")
            return

        files = list(input_path.glob("*.csv"))

    if not files:
        logger.warning("No CSV files found.")
        return

    logger.info(f"Combining {len(files)} files")

    for file in files:
        try:
            with open(file, mode="r", encoding="utf-8") as f:
                reader = csv.DictReader(f)

                for row in reader:
                    name = row.get("name", "").strip()
                    phone = row.get("phone", "").strip()

                    key = (name, phone)

                    if key not in seen:
                        seen.add(key)
                        all_data.append(row)

        except Exception as e:
            logger.error(f"Error reading {file}: {e}")

    if not all_data:
        logger.warning("No data to combine.")
        return

    keys = ["name", "phone", "website", "rating", "maps_link"]
    output_file_path = output_path / output_file

    try:
        with open(output_file_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(all_data)

        logger.info(f"Saved {len(all_data)} leads to {output_file_path}")

    except Exception as e:
        logger.error(f"Error writing file: {e}")
