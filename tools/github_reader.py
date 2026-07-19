import requests
from tools.logger import logger


def get_repo_info(repo_url: str):
    """
    Extract owner and repository name from a GitHub URL.
    """

    parts = repo_url.rstrip("/").split("/")

    if len(parts) < 5:
        raise ValueError("Invalid GitHub repository URL.")

    owner = parts[-2]
    repo = parts[-1]

    return owner, repo


def fetch_readme(repo_url: str):
    """
    Download README.md from a public GitHub repository.
    """
    logger.log("fetch_readme", repo_url)
    owner, repo = get_repo_info(repo_url)

    branches = ["main", "master"]

    for branch in branches:

        raw_url = (
            f"https://raw.githubusercontent.com/"
            f"{owner}/{repo}/{branch}/README.md"
        )

        response = requests.get(raw_url)

        if response.status_code == 200:
            return response.text

    raise FileNotFoundError("README.md not found.")