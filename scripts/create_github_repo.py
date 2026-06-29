"""
Create the GitHub repository gaillard111/mttv-snippets via the GitHub API,
using the stored Windows credential for authentication.
"""
import json
import subprocess
import sys
import urllib.request


def get_git_credential(protocol: str, host: str) -> dict:
    """Retrieve a stored credential from Git's credential helper."""
    proc = subprocess.run(
        ["git", "credential", "fill"],
        input=f"protocol={protocol}\nhost={host}\n\n",
        capture_output=True,
        text=True,
        timeout=10,
    )
    if proc.returncode != 0:
        print(f"Error getting credential: {proc.stderr}", file=sys.stderr)
        sys.exit(1)
    result = {}
    for line in proc.stdout.strip().split("\n"):
        if "=" in line:
            key, val = line.split("=", 1)
            result[key.strip()] = val.strip()
    return result


def create_github_repo(token: str, repo_name: str, description: str, private: bool = False):
    """Create a repository on GitHub using the API."""
    url = "https://api.github.com/user/repos"
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "mttv-snippets-creator/1.0",
    }
    payload = {
        "name": repo_name,
        "description": description,
        "private": private,
        "auto_init": False,
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            print(f"[OK] Repository '{data['full_name']}' created successfully!")
            print(f"     URL: {data['html_url']}")
            print(f"     Clone: {data['clone_url']}")
            return data
    except urllib.request.HTTPError as e:
        error_body = e.read().decode("utf-8")
        print(f"[ERROR] HTTP Error {e.code}: {error_body}", file=sys.stderr)
        if e.code == 422:
            print("   (Repository may already exist)")
        sys.exit(1)


if __name__ == "__main__":
    cred = get_git_credential("https", "github.com")
    token = cred.get("password", "")
    username = cred.get("username", "")

    if not token:
        print("[ERROR] No password/token found in stored credential", file=sys.stderr)
        print("   Stored keys:", list(cred.keys()), file=sys.stderr)
        sys.exit(1)

    print(f"[KEY] Authenticated as: {username}")
    create_github_repo(
        token=token,
        repo_name="mttv-snippets",
        description="MTTV Snippets — Pistes de Moindre Résistance. MPVR quorum routing, SCS signature validation, sober Nginx config.",
    )
