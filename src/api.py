from dataclasses import dataclass
from beartype import beartype
import requests
from exceptions import UserNotFoundError

GITHUB_API_URL = "https://api.github.com/users/"

@beartype
@dataclass
class RequestUserData:
    github_username: str

    def __post_init__(self):
        # Sending an HTTP request with GET method
        self.__response = requests.get(f"{GITHUB_API_URL}{self.github_username}")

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

        self.important_user_data = {
            "url": self.url,
            "username": self.username,
            "name": self.name,
            "bio": self.bio,
            "location": self.location,
            "avatar": self.avatar,
            "public_repos": self.public_repos,
            "followers": self.followers,
            "following": self.following,
            "joined_date": self.joined_date
        }