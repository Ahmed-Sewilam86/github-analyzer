import pandas as pd
import logging
from datetime import datetime
from config import SEARCH_QUERY, SEARCH_LOCATION


def process_search_results(repositories: list) -> dict:
    """
    Process GitHub search results.

    Args:
        repositories (list): List of repositories from search.

    Returns:
        dict: Dictionary containing processed data.
    """
    try:
        repos_data = []
        languages = {}
        owners = []

        if not repositories:
            raise ValueError("No repositories found for the given search query.")

        for repo in repositories:
            # Count languages
            lang = repo.get("language") or "Unknown"
            languages[lang] = languages.get(lang, 0) + 1

            # Collect owner info
            owner = repo.get("owner", {})
            owners.append(owner.get("login", "Unknown"))

            repos_data.append({
                "Repository": repo.get("name"),
                "Owner": owner.get("login"),
                "Description": repo.get("description") or "No description",
                "Language": lang,
                "Stars": repo.get("stargazers_count", 0),
                "Forks": repo.get("forks_count", 0),
                "Created At": repo.get("created_at", "")[:10],
                "Last Updated": repo.get("updated_at", "")[:10],
                "URL": repo.get("html_url"),
            })

        # Repositories DataFrame
        repos_df = pd.DataFrame(repos_data)
        repos_df = repos_df.sort_values(by="Stars", ascending=False)

        # Languages breakdown
        languages_df = pd.DataFrame(
            list(languages.items()),
            columns=["Language", "Repositories Count"]
        ).sort_values(by="Repositories Count", ascending=False)

        # Summary
        summary_data = {
            "Search Query": SEARCH_QUERY,
            "Location": SEARCH_LOCATION,
            "Total Results Shown": len(repositories),
            "Most Used Language": max(languages, key=languages.get),
            "Report Generated": datetime.today().strftime("%Y-%m-%d"),
        }
        summary_df = pd.DataFrame([summary_data])

        logging.info("Search results processed successfully.")

        return {
            "summary": summary_df,
            "repositories": repos_df,
            "languages": languages_df,
        }

    except Exception as e:
        logging.error(f"Error processing search results: {e}")
        raise