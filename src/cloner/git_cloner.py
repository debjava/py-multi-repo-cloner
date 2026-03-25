import os
import yaml
from concurrent.futures import ThreadPoolExecutor, as_completed
import git
import time

def clone_all_repos():
    # config = load_config("../repos.yml")
    start_time = time.time()
    config = load_config("repos.yml")
    base_dir = config.get("target_dir", "repos")
    repos = config.get("repos", [])
    max_threads = config.get("max_threads")
    # print(f"Max Threads Used: {max_threads}")

    os.makedirs(base_dir, exist_ok=True)

    print("Please wait, while cloning the repositories...\n")
    with ThreadPoolExecutor(max_workers=max_threads) as executor:
        futures = [
            executor.submit(clone_repo, repo, base_dir)
            for repo in repos
        ]

        for future in as_completed(futures):
            print(future.result())

    print(f"\nAll mentioned repository/repositories have been cloned in the location: {os.path.abspath(base_dir)}")
    end_time = time.time()
    elapsed_time = end_time - start_time
    minutes, seconds = divmod(round(elapsed_time), 60)
    print(f"Total Time Taken to clone: {int(minutes)} minutes, {seconds} seconds")

def clone_repo(repo_cfg, base_dir):
    repo_url = repo_cfg["url"]
    repo_name = get_repos_name(repo_url)
    repo_branch = repo_cfg.get("branch")

    repo_path = os.path.join(base_dir, repo_name)

    if os.path.exists(repo_path):
        return f"Skipped, Repository {repo_name} already exists."

    try:
        print(f"Started Cloning Repository: {repo_name}")
        repo = git.Repo.clone_from(repo_url, repo_path, branch=repo_branch,env={'GIT_SSL_NO_VERIFY': '1'})
        branch_name = repo_branch if repo_branch is not None else "default"
        # return f"Cloned Respository: {repo_name} with Branch: [{repo_branch}]"
        return f"Cloned Respository: {repo_name} with Branch: [{branch_name}]"
    except Exception as e:
        return f"Failed {repo_name}: {e}"

def load_config(yaml_path):
    with open(yaml_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def get_repos_name(clone_url: str):
    repo_name = clone_url.rsplit("/", 1)[1].rsplit(".", 1)[0]
    return repo_name

