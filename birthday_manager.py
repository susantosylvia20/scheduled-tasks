import pandas
import random



class BirthdayManager:
    def __init__(self):
        # self.data = pandas.read_csv("birthdays.csv")
        self.birthdays = self.load_data()

    def load_data(self):
        data = pandas.read_csv("birthdays.csv")
        dict = data.to_dict(orient="records")
        return dict


    def extract_birthday(self, month, day):
        for b in self.birthdays:
            if b["month"] == month and b["day"] == day:
                return b







