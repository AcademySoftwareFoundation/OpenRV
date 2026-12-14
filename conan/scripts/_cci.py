"""Read conan-center-index (CCI) recipe data at a given commit over HTTPS.

Used by validate_packages_yml.py --check-cci and find_cci_ref.py.
"""

import json
import os
import urllib.error
import urllib.parse
import urllib.request

import yaml

CCI_REPO = "conan-io/conan-center-index"


def _get(url: str, headers: dict | None = None) -> bytes | None:
    """Return the body of url, or None on HTTP 404."""
    request = urllib.request.Request(url, headers=headers or {})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def conandata_versions(ref: str, name: str, cci_folder: str) -> set[str] | None:
    """Return the versions listed under sources in the recipe's conandata.yml at ref.

    Returns None if the recipe folder or its conandata.yml does not exist at ref.
    """
    body = _get(f"https://raw.githubusercontent.com/{CCI_REPO}/{ref}/recipes/{name}/{cci_folder}/conandata.yml")
    if body is None:
        return None
    # BaseLoader keeps every key a string, so an unquoted 1.20 is not read as the float 1.2.
    data = yaml.load(body, Loader=yaml.BaseLoader) or {}
    return set(data.get("sources") or {})


def recipe_commits(name: str, cci_folder: str, max_pages: int = 10):
    """Yield the SHAs of CCI master commits that touch recipes/<name>/<cci_folder>, newest first.

    Uses the GitHub API. Set GITHUB_TOKEN to avoid the unauthenticated rate limit.
    """
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    path = urllib.parse.quote(f"recipes/{name}/{cci_folder}")
    for page in range(1, max_pages + 1):
        url = f"https://api.github.com/repos/{CCI_REPO}/commits?path={path}&per_page=100&page={page}"
        commits = json.loads(_get(url, headers) or b"[]")
        if not commits:
            return
        for commit in commits:
            yield commit["sha"]
