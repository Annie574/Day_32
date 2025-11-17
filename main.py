import datetime as dt
import pandas as pd
import smtplib
from random import choice

##################### Extra Hard Starting Project ######################
MY_MAIL = ""
MY_PASSWORD = ""

# 1. Update the birthdays.csv >> DONE

# 2. Check if today matches a birthday in the birthdays.csv
birthday_dates = pd.read_csv("birthdays.csv")
letter_number = choice((1,2,3))
today = dt.datetime.today()
letter = []

'''
birthday_dict = {(row.month, row.day):row for (index, row) in birthday_dates.iterrows()}
today_tuple = (today.month, today.day)
if today_tuple in birthday_dict:
    ...
'''
for row in birthday_dates.iterrows():
    if row[1]["month"] == today.month and row[1]["day"] == today.day:
# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
        with open(f"letter_templates/letter_{letter_number}.txt") as file:
            template = file.readlines()
        for line in template:
            line = line.replace("[NAME]", row[1]["name"])
            letter.append(line)
        letter = "".join(letter)

# 4. Send the letter generated in step 3 to that person's email address.
        with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
            connection.starttls()
            connection.login(user=MY_MAIL, password=MY_PASSWORD)
            connection.sendmail(
                from_addr=MY_MAIL,
                to_addrs=row[1]["email"],
                msg=f"Subject:Birthday Wishes!\n\n{letter}"
            )




