import csv
from pathlib import Path
from datetime import datetime
from utils.logger import get_logger

logger = get_logger(__name__)


class Exporter:
    def export(self, data, filename="leads.csv"):
        if not data:
            logger.warning("No data to export.")
            return

        keys = ["name", "phone", "website", "rating", "maps_link"]

        try:
            data_dir = Path("data")
            data_dir.mkdir(exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            base_name = Path(filename).stem
            new_filename = f"{base_name}_{timestamp}.csv"

            file_path = data_dir / new_filename

            with open(file_path, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=keys)
                writer.writeheader()
                writer.writerows(data)

            logger.info(f"Saved {len(data)} leads to {file_path}")

        except Exception as e:
            logger.error(f"Export failed: {e}")
