# bankcore.py

branch_id = 2057

# list to store users
# format: [customer_id, name, password]
users_info = []

# counter for generating customer IDs
user_count = 0


def create_account(name, password):
    global user_count

    user_count += 1
    customer_id = f"{branch_id}-{user_count}"

    user = [customer_id, name, password]
    users_info.append(user)

    print("Account created successfully!")
    print("Your Customer ID:", customer_id)

    return customer_id


def login(customer_id, password):

    for user in users_info:
        if user[0] == customer_id and user[2] == password:
            print("Login Successful!")
            return True

    print("Invalid login")
    return False