import os
import requests
from dotenv import load_dotenv
from tools.logger import logger

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {GITHUB_TOKEN}"
}


def search_repository(repo_url: str):
    """
    Fetch all files from a GitHub repository using the GitHub REST API.
    """

    logger.log("search_repository", repo_url)

    parts = repo_url.rstrip("/").split("/")

    if len(parts) < 5:
        raise ValueError("Invalid GitHub repository URL.")

    owner = parts[-2]
    repo = parts[-1]

    # Repository Information
    repo_api = f"https://api.github.com/repos/{owner}/{repo}"

    repo_response = requests.get(repo_api, headers=HEADERS)

    if repo_response.status_code != 200:
        raise Exception(
            f"GitHub API Error ({repo_response.status_code})\n"
            f"{repo_response.text}"
        )

    repo_info = repo_response.json()

    default_branch = repo_info.get("default_branch")

    if not default_branch:
        raise Exception("Could not determine the default branch.")

    # Branch Information
    branch_api = (
        f"https://api.github.com/repos/"
        f"{owner}/{repo}/branches/{default_branch}"
    )

    branch_response = requests.get(branch_api, headers=HEADERS)

    if branch_response.status_code != 200:
        raise Exception(
            f"GitHub API Error ({branch_response.status_code})\n"
            f"{branch_response.text}"
        )

    sha = branch_response.json()["commit"]["sha"]

    # Repository Tree
    tree_api = (
        f"https://api.github.com/repos/"
        f"{owner}/{repo}/git/trees/{sha}?recursive=1"
    )

    tree_response = requests.get(tree_api, headers=HEADERS)

    if tree_response.status_code != 200:
        raise Exception(
            f"GitHub API Error ({tree_response.status_code})\n"
            f"{tree_response.text}"
        )

    tree = tree_response.json()["tree"]

    files = []

    for item in tree:
        if item["type"] == "blob":
            files.append(item["path"])

    return files