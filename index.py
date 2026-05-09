from datetime import datetime, timedelta
import random
import re

# TASK 1

def get_days_from_today(date):
    try:
        return (datetime.today() - datetime.strptime(date, "%Y-%m-%d")).days
    except ValueError:
        return "Incorrect date format. Try YYYY-MM-DD"

    
print(get_days_from_today("2025-05-06"))



# TASK 2



def get_numbers_ticket(min, max, quantity):
    sequence_list = []


    if min <  1  or max > 1000 or min > max:
        return []
    
    if quantity < 1 or quantity > (max-min +1):
        return []
    
    for num in range(min, max+1):
        sequence_list.append(num)


    lottery_numbers = random.sample(sequence_list, k=quantity)

    return sorted(lottery_numbers)


print(get_numbers_ticket(1, 49, 6))
print(get_numbers_ticket(1, 36, 5))
    

# TASK 3



def normalize_phone(phone_number):

    modify_phone = re.sub(r'[^0-9+]', '', phone_number)
    if modify_phone.startswith("+38"):
        return modify_phone
    elif modify_phone.startswith("38"):
        return "+" + modify_phone
    else:
        return "+38" + modify_phone


    return modify_phone


print(normalize_phone(" 095i 745-77-75 "))


# TASK4



users = [
{"name": "Karl Brim", "birthday": "1970.07.23"},
{"name": "Dolores Limbr", "birthday": "2000.05.23"},
{"name": "Yaniss Krivch", "birthday": "1990.05.15"},
{"name": "Christian Bale", "birthday": "1998.10.11"},
{"name": "Kim Besinger", "birthday": "1985.07.11"},
{"name": "Elden Flower", "birthday": "2003.12.31"},
{"name": "Tom Hamsword", "birthday": "1990.03.13"},
]


def get_upcoming_birthdays(users):

    upcoming_birthdays = []
    today = datetime.today().date()
    end_day = today + timedelta(days=7)
    

    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year >= today and birthday_this_year <= end_day:
            week_day = birthday_this_year.weekday()
            
            if week_day == 5:
                upcoming_birthdays.append({'name': user["name"], 'congratulation_date': (birthday_this_year + timedelta(days=2)).strftime("%Y.%m.%d")})
            elif week_day == 6:
                print('6')
                upcoming_birthdays.append({'name': user["name"], 'congratulation_date': (birthday_this_year + timedelta(days=1)).strftime("%Y.%m.%d")})
            else:
                upcoming_birthdays.append({'name': user["name"], 'congratulation_date': birthday_this_year.strftime("%Y.%m.%d")})

    return upcoming_birthdays
    
print(get_upcoming_birthdays(users))


