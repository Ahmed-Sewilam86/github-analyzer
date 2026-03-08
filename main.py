import logging
from config import OUTPUT_FILE, LOG_FILE, SEARCH_QUERY, SEARCH_LOCATION
from api_client import search_repositories
from data_processor import process_search_results
from report_generator import generate_excel_report


def setup_logging():
    """
    Configure logging settings.
    """
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )


def main():
    """
    Main execution pipeline for GitHub analyzer.
    """
    try:
        logging.info("GitHub analyzer process started.")

        print(f"Searching for: {SEARCH_QUERY} in {SEARCH_LOCATION}")

        # Step 1: Search repositories
        repositories = search_repositories()

        # Step 2: Process data
        processed_data = process_search_results(repositories)

        # Step 3: Generate report
        generate_excel_report(str(OUTPUT_FILE), processed_data)

        logging.info("GitHub analyzer process completed successfully.")
        print("GitHub report generated successfully.")
        print(f"Report saved to: {OUTPUT_FILE}")

    except Exception as e:
        logging.error(f"GitHub analyzer process failed: {e}")
        print("An error occurred. Check the log file for details.")


if __name__ == "__main__":
    setup_logging()
    main()