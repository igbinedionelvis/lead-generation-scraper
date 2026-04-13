import argparse
from scraper.google_maps_scraper import scrape_google_maps
from exporter import Exporter
from utils.logger import get_logger

logger = get_logger(__name__)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--keyword", required=True)
    parser.add_argument("--location", required=True)
    args = parser.parse_args()

    query = f"{args.keyword} in {args.location}"
    logger.info(f"Searching: {query}")

    results = scrape_google_maps(query)

    exporter = Exporter()
    filename = f"{args.keyword}_{args.location}".replace(" ", "_") + ".csv"
    exporter.export(results, filename=filename)

    logger.info("Done")


if __name__ == "__main__":
    main()
