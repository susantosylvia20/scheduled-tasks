##################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.




from birthday_manager import BirthdayManager
from email_settings import Email_Settings
import datetime as dt

now = dt.datetime.now()
day = now.day
month = now.month

birthday_manager = BirthdayManager()
# print(f"{month}, {day}")
selected_bd = birthday_manager.extract_birthday(month, day)
# print(selected_bd)

if selected_bd:
    email_settings = Email_Settings()
    content = email_settings.construct_email_body(selected_bd["name"])
    email_settings.send_email(content, selected_bd["email"], "Happy Birthday")
