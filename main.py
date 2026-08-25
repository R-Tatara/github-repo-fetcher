import os
from itertools import islice

from github import Auth, Github, GithubException
from datetime import datetime, timedelta

TARGET_ORGANIZATION = "your_organization_name"
TARGET_REPOSITORY = "your_repository_full_name"


def _get_client_instance() -> Github | None:
    """環境変数からトークンを取得し、GitHub クライアントを生成する。"""
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        print("[Error] GITHUB_TOKEN environment variable is not set.")
        return None

    return Github(auth=Auth.Token(token))


def get_user_info() -> None:
    """GitHub ユーザーの基本情報を表示する。"""
    client = _get_client_instance()
    if client is None:
        return
    user = client.get_user()

    print(f"login: {user.login}")
    print(f"name: {user.name or '-'}")
    print(f"email: {user.email or '-'}")
    print(f"id: {user.id}")
    print(f"type: {user.type}")
    print(f"url: {user.html_url}")


def get_repos_list(organization_name: str) -> None:
    """組織に属するリポジトリ一覧を表示する。"""
    client = _get_client_instance()
    if client is None:
        return

    try:
        organization = client.get_organization(organization_name)
        repositories = organization.get_repos()
    except GithubException as exception:
        print(f"failed to fetch repository list: {exception}")
        return

    print(f"organization: {organization.login}")
    print("repositories:")
    for repository in repositories:
        print(f"- {repository.full_name}")


def get_repo_info(repository_full_name: str) -> None:
    """リポジトリのブランチ一覧とルート配下の内容を表示する。"""
    client = _get_client_instance()
    if client is None:
        return

    try:
        repository = client.get_repo(repository_full_name)
        branches = repository.get_branches()
        root_contents = repository.get_contents("")
    except GithubException as exception:
        print(f"failed to fetch repository info: {exception}")
        return

    print(f"repository: {repository.full_name}")
    print("branches:")
    for branch in branches:
        print(f"- {branch.name}")

    print("root contents:")
    for content in root_contents:
        print(f"- [{content.type}] {content.path}")


def search_global_repo() -> None:
    """インターネット上のリポジトリを検索する。"""
    client = _get_client_instance()
    if client is None:
        return

    # 検索クエリの作成
    one_week_ago = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
    query = f"language:python created:>{one_week_ago}"

    try:
        search_results = client.search_repositories(query=query, sort="stars", order="desc")
    except GithubException as exception:
        print(f"failed to search repositories: {exception}")
        return

    print("search results (top 5):")
    for repository in islice(search_results, 5):
        print(f"Name: {repository.full_name}")
        print(f"Stars: {repository.stargazers_count}")
        print(f"URL: {repository.html_url}")
        print(f"Created: {repository.created_at}")


def main() -> None:
    get_user_info()
    get_repos_list(TARGET_ORGANIZATION)
    get_repo_info(TARGET_REPOSITORY)
    search_global_repo()


if __name__ == "__main__":
    main()
