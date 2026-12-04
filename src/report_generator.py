from dataclasses import dataclass
from beartype import beartype
from api import RequestUserData as UserDataObject
from pathlib import Path
from exceptions import ReportAlreadyExistsError, TemplateNotFoundError

DEFAULT_REPORT_PATH = "./reports/"
DEFAUTL_CSS_PATH = "../static/style.css"
DEFAULT_TEMPLATE_PATH = "./templates/report.html"
DEFAULT_ENCODING = "UTF-8"

@beartype
@dataclass
class Report:
    user_data_object: UserDataObject
    report_path: str | None = DEFAULT_REPORT_PATH
    css_path: str | None = DEFAUTL_CSS_PATH
    template_path: str | None = DEFAULT_TEMPLATE_PATH
    file_encoding: str | None = DEFAULT_ENCODING

    def __post_init__(self):
        self.__path = Path(self.report_path + self.user_data_object.username.lower() + ".html")
        self.__template = Path(self.template_path)

        if not self.__template.exists():
            raise TemplateNotFoundError(f"Template not found at path \"{self.template_path}\"")

        self.__html_data = []

        with self.__template.open(mode="r", encoding=self.file_encoding) as file:
            for line in file:
                self.__html_data.append(line)

        self.__placeholders = self.user_data_object.important_user_data
        self.__placeholders["css_path"] = self.css_path

        for index, line in enumerate(self.__html_data):
            for key, value in self.__placeholders.items():
                placeholder = f"%{key}%"

                if placeholder in line:
                    if value is None:
                        self.__html_data[index] = self.__html_data[index].replace(placeholder, "undefined")
                    else:
                        self.__html_data[index] = self.__html_data[index].replace(placeholder, str(value))


    def print_report(self, html_data: bool | None = False):
        if html_data:
            for line in self.__html_data:
                print(line)
        else:
            for key, value in self.__placeholders.items():
                if key == "css_path":
                    continue
                elif key == "user_data_object":
                    continue
                elif key == "report_path":
                    continue
                elif key == "template_path":
                    continue
                elif key == "file_encoding":
                    continue
                
                print(f"{key}: {value}")

    def save_report(self):
        with self.__path.open(mode="w", encoding=self.file_encoding) as file:
            file.writelines(self.__html_data)