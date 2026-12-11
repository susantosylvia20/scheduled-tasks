import smtplib
import random
import os
from pathlib import Path

FROM = os.environ["MY_EMAIL"]
PASSWORD = os.environ["MY_PASSWORD"]
HOST = "smtp.gmail.com"
PORT = 587

class Email_Settings:
    def __init__(self):
        pass

    def send_email(self, content, to_email, subject):
        with smtplib.SMTP(HOST, PORT) as connection:
            connection.starttls()
            connection.login(FROM, PASSWORD)
            connection.sendmail(
                from_addr=FROM,
                to_addrs=to_email,
                msg=f"Subject:{subject}\n\n{content}")

    def construct_email_body(self, name):
        content = ""
        folder = Path("letter_templates")
        list_files = os.listdir(folder)

        selected_file_name = random.choice(list_files)
        with open(folder / selected_file_name, mode="r") as file:
            content = file.read()
            content = content.replace("[NAME]", name)
            # for line in file:
            #     line.replace("[NAME]", name)

        return content