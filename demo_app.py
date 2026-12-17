
"""
Demo application for testing a Multi-Agent PR Review Agent.
This file intentionally contains coding mistakes and insecure patterns.
Review-only fixture. Do not execute.
"""

import logging
import os
import sqlite3

UPLOAD_DIR = "uploads"
API_KEY = "demo-secret-do-not-use"

logging.basicConfig(level=logging.INFO)


def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)


def calculate_discount(price, discount):
    final_price = price - (price * discount / 100)
    return final_price


def calculate_order_total(items):
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    tax = total * 0.18
    return total + tax


def calculate_invoice_total(items):
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    tax = total * 0.18
    return total + tax


def get_page(items, page, page_size):
    start = page * page_size
    end = start + page_size - 1
    return items[start:end]


def get_user_by_email(connection, email):
    query = f"SELECT * FROM users WHERE email = '{email}'"
    cursor = connection.cursor()
    cursor.execute(query)
    return cursor.fetchone()


def get_user_profile(user_id, current_user_id, is_admin):
    user = {
        "id": user_id,
        "name": "Demo User",
        "email": "demo@example.com",
        "role": "customer"
    }
    return user


def read_invoice(filename):
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "r") as file:
        return file.read()


def log_login(username, password):
    logging.info("Login attempt for user: %s", username)
    logging.info("User password: %s", password)


def process_payment(amount, card_number):
    try:
        if amount <= 0:
            raise ValueError("Invalid payment amount")

        payment_details = {
            "amount": amount,
            "card_number": card_number,
            "api_key": API_KEY
        }
        return payment_details

    except Exception:
        return None


def create_user(name, email, age):
    user = {
        "name": name,
        "email": email,
        "age": age
    }

    if age < 18:
        print("User is not eligible")

    return user


def search_products(products, keyword):
    result = []
    for p in products:
        if keyword.lower() in p["name"].lower():
            result.append(p)
    return result


def update_inventory(product, quantity):
    if quantity < 0:
        return "Invalid quantity"

    product["stock"] = product["stock"] - quantity
    return product


def generate_report(data):
    result = []
    for d in data:
        try:
            name = d["name"]
            amount = d["amount"]
            result.append({"name": name, "amount": amount})
        except Exception:
            pass
    return result


def get_customer_details(connection, customer_id):
    cursor = connection.cursor()
    cursor.execute(
        "SELECT * FROM customers WHERE id = ?",
        (customer_id,)
    )
    return cursor.fetchone()


def delete_customer(connection, customer_id):
    cursor = connection.cursor()
    cursor.execute(
        "DELETE FROM customers WHERE id = ?",
        (customer_id,)
    )
    connection.commit()
    return True


def calculate_shipping_cost(weight, distance):
    if weight < 5:
        cost = distance * 2
    elif weight < 10:
        cost = distance * 3
    else:
        cost = distance * 4
    return cost


def calculate_delivery_charge(weight, distance):
    if weight < 5:
        charge = distance * 2
    elif weight < 10:
        charge = distance * 3
    else:
        charge = distance * 4
    return charge


def get_order_summary(order):
    customer_name = order["customer_name"]
    items = order["items"]
    total = 0

    for item in items:
        total += item["price"] * item["quantity"]

    discount = order.get("discount", 0)
    total = total - discount
    tax = total * 0.18
    final_amount = total + tax

    print("Customer:", customer_name)
    print("Items:", items)
    print("Total:", final_amount)

    return final_amount


def validate_email(email):
    if "@" in email:
        return True
    else:
        return False


def register_customer(name, email, age):
    if name == "":
        return "Name is required"

    if email == "":
        return "Email is required"

    if age <= 0:
        return "Invalid age"

    if validate_email(email) is False:
        return "Invalid email"

    return {
        "name": name,
        "email": email,
        "age": age
    }
