import httpx
import logging
from config import API_BASE_URL, SEARCH_QUERY, SEARCH_LOCATION, MAX_RESULTS


def search_repositories() -> list:
    """
    Search GitHub repositories by topic and location.

    Returns:
        list: List of repositories data.
    """
    try:
        query = f"{SEARCH_QUERY}" if SEARCH_LOCATION == "worldwide" else f"{SEARCH_QUERY} location:{SEARCH_LOCATION}"
        url = f"{API_BASE_URL}/search/repositories"
        params = {
            "q": query,
            "sort": "stars",
            "order": "desc",
            "per_page": MAX_RESULTS,
        }

        response = httpx.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        logging.info(f"Found {data['total_count']} repositories.")
        return data["items"]

    except httpx.ConnectError:
        logging.error("No internet connection.")
        raise

    except httpx.TimeoutException:
        logging.error("API request timed out.")
        raise

    except Exception as e:
        logging.error(f"Error searching repositories: {e}")
        raise


def get_user_info(username: str) -> dict:
    """
    Fetch GitHub user profile information.

    Args:
        username (str): GitHub username.

    Returns:
        dict: User profile data.
    """
    try:
        url = f"{API_BASE_URL}/users/{username}"
        response = httpx.get(url, timeout=10)
        response.raise_for_status()

        logging.info(f"User info fetched for {username}.")
        return response.json()

    except Exception as e:
        logging.error(f"Error fetching user info for {username}: {e}")
        raise