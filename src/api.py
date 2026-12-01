from dataclasses import dataclass
from beartype import beartype
import requests
from exceptions import UserNotFoundError

GITHUB_API_URL = "https://api.github.com/users/"
REPOS_ENDPOINT = "/repos"
TIMEOUT = 5

@beartype
@dataclass
class RequestUserData:
    github_username: str
    get_repos: bool | None = True
    timeout: int | float | None = TIMEOUT

    def __post_init__(self):
        # Sending an HTTP request with GET method
        self.__response = requests.get(url=f"{GITHUB_API_URL}{self.github_username}", timeout=self.timeout)

        # Checking if the user exists
        if self.__response.status_code == 404:
            raise UserNotFoundError("Your requested user doesn't exist!")

        self.json = self.__response.json()

        # Adding the important stuff to the instance object
        self.url = self.json["html_url"]
        self.username = self.json["login"]
        self.name = self.json["name"]
        self.bio = self.json["bio"]
        self.location = self.json["location"]
        self.avatar = self.json["avatar_url"]
        self.public_repos = self.json["public_repos"]
        self.followers = self.json["followers"]
        self.following = self.json["following"]
        self.joined_date = self.json["created_at"].split("T")[0]

        # Requesting the data of repositories if the feature is enabled
        if self.get_repos:
            self.__repos_response = requests.get(url=f"{GITHUB_API_URL}{self.username}{REPOS_ENDPOINT}")
            self.__repos = self.__repos_response.json()

            # Adding the most starred repository
            most_starred_repository = max(self.__repos, key=lambda repo: repo["stargazers_count"])
            self.most_starred_repository = f"{most_starred_repository["name"]} ({most_starred_repository["stargazers_count"]})"

            # Adding the total stars
            self.total_stars = sum([repo["stargazers_count"] for repo in self.__repos], start=0)

            # Adding the total forks
            self.total_forks = sum([repo["forks"] for repo in self.__repos])

            # Adding the most used programming language

            ## Listing the repositories that have a used programming language
            repositories_with_language = [
                repo
                for repo in self.__repos
                if repo["language"] is not None
            ]

            ## Listing the used languages
            used_languages = [
                repo["language"]
                for repo in repositories_with_language
            ]

            ## Finding the usage times of each used language
            used_languages_and_usages = [
                (used_language, len([
                    repo 
                    for repo in repositories_with_language
                    if repo["language"] == used_languages
                ]))
                for used_language in used_languages
            ]

            ## Finally finding the most used programming language
            self.most_used_programming_language = list(max(used_languages_and_usages, key=lambda used_language: used_language[1]))[0]



        self.important_user_data = {
        "url": self.url,
        "username": self.username,
        "name": self.name,
        "bio": self.bio,
        "location": self.location,
        "avatar": self.avatar,
        "joined_date": self.joined_date,
        "profile_stats": {
            "public_repos": self.public_repos,
            "followers": self.followers,
            "following": self.following
        },
        "repo_data": {
            "most_starred_repository": self.most_starred_repository,
            "total_forks": self.total_forks,
            "total_stars": self.total_stars,
            "most_used_programming_language": self.most_used_programming_language
        }
    }