import csv
import random
from datetime import date, timedelta

# --- 1. Generate Countries ---
countries = [
    {"country_id": 1, "country_code": "IN", "country_alpha2_code": "IN", "name": "India", "language": "Hindi"},
    {"country_id": 2, "country_code": "GB", "country_alpha2_code": "GB", "name": "United Kingdom", "language": "English"},
    {"country_id": 3, "country_code": "RU", "country_alpha2_code": "RU", "name": "Russia", "language": "Russian"},
    {"country_id": 4, "country_code": "FR", "country_alpha2_code": "FR", "name": "France", "language": "French"},
    {"country_id": 5, "country_code": "DE", "country_alpha2_code": "DE", "name": "Germany", "language": "German"},
    {"country_id": 6, "country_code": "IT", "country_alpha2_code": "IT", "name": "Italy", "language": "Italian"},
    {"country_id": 7, "country_code": "ES", "country_alpha2_code": "ES", "name": "Spain", "language": "Spanish"},
    {"country_id": 8, "country_code": "CN", "country_alpha2_code": "CN", "name": "China", "language": "Chinese"},
    {"country_id": 9, "country_code": "JP", "country_alpha2_code": "JP", "name": "Japan", "language": "Japanese"},
    {"country_id": 10, "country_code": "BR", "country_alpha2_code": "BR", "name": "Brazil", "language": "Portuguese"},
]

with open("countriesnew.csv", "w", newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=["country_id", "country_code", "country_alpha2_code", "name", "language"])
    writer.writeheader()
    for country in countries:
        writer.writerow(country)

# --- 2. Generate Subscriptions ---
subscriptions = [
    {
        "subscription_id": 1,
        "display_name": "Free",
        "subscription_name": "Free Plan",
        "product_code": "FREE001",
        "subscription_active": True,
        "subscription_code": "SUB_FREE",
        "description": "Basic free subscription with limited features.",
        "cost": 0.00,
        "no_of_users": 3,
        "frequency": "Monthly"
    },
    {
        "subscription_id": 2,
        "display_name": "Standard",
        "subscription_name": "Standard Plan",
        "product_code": "STD001",
        "subscription_active": True,
        "subscription_code": "SUB_STD",
        "description": "Standard subscription with more features.",
        "cost": 19.99,
        "no_of_users": 10,
        "frequency": "Monthly"
    },
    {
        "subscription_id": 3,
        "display_name": "Premium",
        "subscription_name": "Premium Plan",
        "product_code": "PREM001",
        "subscription_active": True,
        "subscription_code": "SUB_PREM",
        "description": "Premium subscription with all features.",
        "cost": 49.99,
        "no_of_users": 50,
        "frequency": "Monthly"
    },
    {
        "subscription_id": 4,
        "display_name": "Enterprise",
        "subscription_name": "Enterprise Plan",
        "product_code": "ENT001",
        "subscription_active": True,
        "subscription_code": "SUB_ENT",
        "description": "Enterprise subscription for large organizations.",
        "cost": 199.99,
        "no_of_users": 500,
        "frequency": "Yearly"
    }
]

with open("subscriptions.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "subscription_id", "display_name", "subscription_name", "product_code",
        "subscription_active", "subscription_code", "description", "cost",
        "no_of_users", "frequency"
    ])
    writer.writeheader()
    for sub in subscriptions:
        writer.writerow(sub)

# --- 3. Generate Clients ---
UK_COUNTRY_ID = 2
INDIA_COUNTRY_ID = 1
SUBSCRIPTION_IDS = [sub["subscription_id"] for sub in subscriptions]

clients = []

# Track users per subscription to not exceed max allowed
subscription_user_count = {sub_id: 0 for sub_id in SUBSCRIPTION_IDS}
subscription_max_users = {sub["subscription_id"]: sub["no_of_users"] for sub in subscriptions}

def get_available_subscription():
    available = [sid for sid in SUBSCRIPTION_IDS if subscription_user_count[sid] < subscription_max_users[sid]]
    return random.choice(available) if available else None

# Generate 20 UK clients
for i in range(1, 21):
    sub_id = get_available_subscription()
    if sub_id is None:
        break
    subscription_user_count[sub_id] += 1
    clients.append({
        "client_id": i,
        "legal_name": f"LegalName_UK_{i}",
        "business_name": f"Business_UK_{i}",
        "is_active": True,
        "activated_date": date.today().isoformat(),
        "inactivated_date": "",
        "country_id": UK_COUNTRY_ID,
        "subscription_id": sub_id
    })

# Generate 10 India clients
for i in range(21, 31):
    sub_id = get_available_subscription()
    if sub_id is None:
        break
    subscription_user_count[sub_id] += 1
    clients.append({
        "client_id": i,
        "legal_name": f"LegalName_IN_{i-20}",
        "business_name": f"Business_IN_{i-20}",
        "is_active": True,
        "activated_date": date.today().isoformat(),
        "inactivated_date": "",
        "country_id": INDIA_COUNTRY_ID,
        "subscription_id": sub_id
    })

# Mark 3 random clients as inactive
inactive_indices = random.sample(range(len(clients)), 3)
for idx in inactive_indices:
    clients[idx]["is_active"] = False
    clients[idx]["inactivated_date"] = (date.today() + timedelta(days=30)).isoformat()

with open("clients.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "client_id", "legal_name", "business_name", "is_active",
        "activated_date", "inactivated_date", "country_id", "subscription_id"
    ])
    writer.writeheader()
    for client in clients:
        writer.writerow(client)

        # --- 4. Generate Restaurants ---
total_restaurants = 50
uk_restaurants = int(total_restaurants * 0.8)  # 40
india_restaurants = total_restaurants - uk_restaurants  # 10

restaurants = []

# Get UK and India client IDs
uk_client_ids = [c["client_id"] for c in clients if c["country_id"] == UK_COUNTRY_ID]
india_client_ids = [c["client_id"] for c in clients if c["country_id"] == INDIA_COUNTRY_ID]

# Assign UK restaurants
for i in range(1, uk_restaurants + 1):
    client_id = random.choice(uk_client_ids)
    restaurants.append({
        "id": i,
        "name": f"Restaurant_UK_{i}",
        "legal_name": f"Legal_Restaurant_UK_{i}",
        "client_id": client_id,
        "country_id": UK_COUNTRY_ID
    })

# Assign India restaurants
for i in range(uk_restaurants + 1, total_restaurants + 1):
    client_id = random.choice(india_client_ids)
    restaurants.append({
        "id": i,
        "name": f"Restaurant_IN_{i - uk_restaurants}",
        "legal_name": f"Legal_Restaurant_IN_{i - uk_restaurants}",
        "client_id": client_id,
        "country_id": INDIA_COUNTRY_ID
    })

with open("restaurants.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "id", "name", "legal_name", "client_id", "country_id"
    ])
    writer.writeheader()
    for restaurant in restaurants:
        writer.writerow(restaurant)

    # --- 5. Generate Roles and Departments ---
roles = [
    {"role_id": 1, "role_name": "Manager"},
    {"role_id": 2, "role_name": "Chef"},
    {"role_id": 3, "role_name": "Waiter"},
    {"role_id": 4, "role_name": "Cashier"},
]
departments = [
    {"department_id": 1, "department_name": "Operations"},
    {"department_id": 2, "department_name": "Kitchen"},
    {"department_id": 3, "department_name": "Service"},
    {"department_id": 4, "department_name": "Finance"},
]
with open("departments.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "department_id", "department_name", "department_code"
    ])
    writer.writeheader()
    for dept in departments:
        writer.writerow({
            "department_id": dept["department_id"],
            "department_name": dept["department_name"],
            "department_code": f"DEPT_{dept['department_id']}"
        })
from datetime import datetime

now = datetime.now().isoformat(sep=' ', timespec='seconds')

roles_data = [
    {
        "role_id": 1,
        "name": "Manager",
        "guard_name": "manager_guard",
        "created_at": now,
        "updated_at": now,
        "department_id": 1
    },
    {
        "role_id": 2,
        "name": "Chef",
        "guard_name": "chef_guard",
        "created_at": now,
        "updated_at": now,
        "department_id": 2
    },
    {
        "role_id": 3,
        "name": "Waiter",
        "guard_name": "waiter_guard",
        "created_at": now,
        "updated_at": now,
        "department_id": 3
    },
    {
        "role_id": 4,
        "name": "Cashier",
        "guard_name": "cashier_guard",
        "created_at": now,
        "updated_at": now,
        "department_id": 4
    }
]

with open("roles.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "role_id", "name", "guard_name", "created_at", "updated_at", "department_id"
    ])
    writer.writeheader()
    for role in roles_data:
        writer.writerow(role)
total_users = 300
users = []

# Track how many users each client has
client_user_count = {client["client_id"]: 0 for client in clients}
client_user_limit = {client["client_id"]: next(sub["no_of_users"] for sub in subscriptions if sub["subscription_id"] == client["subscription_id"]) for client in clients}

restaurant_ids = [r["id"] for r in restaurants]
role_ids = [r["role_id"] for r in roles_data]

user_id = 1
while user_id <= total_users:
    restaurant_id = random.choice(restaurant_ids)
    restaurant = next(r for r in restaurants if r["id"] == restaurant_id)
    client_id = restaurant["client_id"]
    client = next(c for c in clients if c["client_id"] == client_id)
    country_id = client["country_id"]
    role_id = random.choice(role_ids)

    # Check if client has reached their subscription user limit
    if client_user_count[client_id] >= client_user_limit[client_id]:
        continue  # skip this client, try another

    users.append({
        "user_id": user_id,
        "name": f"User_{user_id}",
        "email": f"user{user_id}@example.com",
        "role_id": role_id,
        "country_id": country_id,
        "client_id": client_id,
        "restaurant_id": restaurant_id
    })
    client_user_count[client_id] += 1
    user_id += 1

with open("users.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "user_id", "name", "email", "role_id", "country_id", "client_id", "restaurant_id"
    ])
    writer.writeheader()
    for user in users:
        writer.writerow(user)
    
from datetime import datetime

tax_types = ["VAT", "GST", "Sales Tax", "Service Tax"]
tax_percentages = [5.0, 12.0, 18.0, 20.0, 7.5, 15.0, 10.0, 8.0, 6.0, 25.0]

tax_infos = []
for idx, country in enumerate(countries, start=1):
    tax_infos.append({
        "tax_info_id": idx,
        "country_id": country["country_id"],
        "tax_type": random.choice(tax_types),
        "tax_percentage": tax_percentages[idx % len(tax_percentages)],
        "date_added": datetime.now().date().isoformat()
    })

with open("tax.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "tax_info_id", "country_id", "tax_type", "tax_percentage", "date_added"
    ])
    writer.writeheader()
    for tax in tax_infos:
        writer.writerow(tax)
    from datetime import timedelta

expense_records = []
expense_id = 1
days = 365

for restaurant in restaurants:
    restaurant_id = restaurant["id"]
    start_date = date.today() - timedelta(days=days)
    for day in range(days):
        exp_date = start_date + timedelta(days=day)
        bills = random.randint(0, 1000) if random.random() > 0.1 else 0
        vendors = random.randint(0, 200) if random.random() > 0.1 else 0
        wage_advance = random.randint(0, 1000) if random.random() > 0.2 else 0
        repairs = random.randint(0, 1200) if random.random() > 0.8 else random.randint(0, 3000) if random.random() > 0.95 else 0
        sundries = random.randint(1, 100) if random.random() > 0.05 else 0

        amount = bills + vendors + wage_advance + repairs + sundries

        expense_records.append({
            "expense_id": expense_id,
            "restaurant_id": restaurant_id,
            "bills": bills,
            "vendors": vendors,
            "wage_advance": wage_advance,
            "repairs": repairs,
            "sundries": sundries,
            "amount": amount,
            "exp_date": exp_date.isoformat()
        })
        expense_id += 1

with open("expense.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "expense_id", "restaurant_id", "bills", "vendors", "wage_advance",
        "repairs", "sundries", "amount", "exp_date"
    ])
    writer.writeheader()
    for record in expense_records:
        writer.writerow(record)
