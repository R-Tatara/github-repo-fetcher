# GitHub Repository Fetcher

This sample fetches GitHub user information, organization repositories, repository metadata, and recently created popular Python repositories.
It uses the GitHub API through PyGithub and prints the results to the terminal.

[![License: MIT](https://img.shields.io/badge/License-MIT-8BB80A.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3572A5.svg?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/uv-managed-6F52B5.svg)](https://docs.astral.sh/uv/)

## Prerequisites

- Python 3.12 or later
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- A GitHub Personal Access Token with permission to read the resources you want to access

## Installation

1. Clone the repository:

	```bash
	git clone https://github.com/your-user/github-repo-fetcher.git
	cd github-repo-fetcher
	```

2. Install the project dependencies:

	```bash
	uv sync
	```

3. Set the `GITHUB_TOKEN` environment variable.

	PowerShell:

	```powershell
	$env:GITHUB_TOKEN = "your_github_token"
	```

	macOS or Linux:

	```bash
	export GITHUB_TOKEN="your_github_token"
	```

4. Open `main.py` and replace the placeholder values:

	```python
	TARGET_ORGANIZATION = "your_organization_name"
	TARGET_REPOSITORY = "your_repository_full_name"
	```

## Usage

Run the script from the project directory:

```bash
uv run python main.py
```

The script displays:

- Your GitHub user information
- Repositories belonging to the configured organization
- Branches and root contents of the configured repository
- The top five recently created Python repositories by stars

## License

MIT
