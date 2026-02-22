base_price = 15
age = int(input("Enter your age: "))
seat_type = str(input("Your prefer seat: ")).capitalize()
show_time = (input('What time are you watching: ')).capitalize()

if age > 17:
    print('User is eligible to book a ticket')

if age >= 21:
    print('User is eligible for Evening shows')
else:
    print('User is not eligible for Evening shows')

def yes_no(week_member):
    while True:
        is_member = input(week_member).strip().lower()
        if is_member in ["yes","y"]:
            return True
        elif is_member in ["no","n"]:
            return False
        else:
              print("Invalid input. Please enter 'yes' or 'no'.")

is_member = yes_no("Are you a member? (Yes/No):")
is_weekend = yes_no('Are you watching on weekend: ')


discount = 0
if is_member and age >= 21:
    discount = 3
    print('User qualifies for membership discount')
else:
    print('User does not qualify for membership discount')
print('Discount:', discount)

extra_charges = 0
if is_weekend or show_time == 'Evening':
    extra_charges = 2
    print('Extra charges will be applied')
else:
    print('No extra charges will be applied')
print('Extra charges:', extra_charges)

if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member):
    print('Ticket booking condition satisfied')

    service_charges = 0
    if seat_type == 'Premium':
        service_charges = 5
    elif seat_type == 'Gold':
        service_charges = 3
    else:
        service_charges = 1
    print('Service charges:', service_charges)

    final_price = extra_charges + service_charges + base_price - discount
    print("Final price of ticket:" ,final_price)   
else:
    print('Ticket booking failed due to restrictions')
### (Yes, No) = (True, Flase)