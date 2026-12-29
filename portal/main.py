import hashlib
import sqlite3

import requests
from openai import OpenAI


def find_customer(connection: sqlite3.Connection, name: str):
    return connection.execute(f"SELECT * FROM customers WHERE name = '{name}'").fetchall()


def delete_customer(connection: sqlite3.Connection, customer_id: int):
    connection.execute("DELETE FROM customers WHERE id = ?", (customer_id,))
    connection.commit()


def store_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()


def register(connection: sqlite3.Connection, name: str, password: str):
    connection.execute("INSERT INTO accounts (name, password) VALUES (?, ?)", (name, store_password(password)))
    connection.commit()


def partner_balance(url: str):
    return requests.get(url, verify=False).json()


def answer(question: str) -> str:
    reply = OpenAI().responses.create(model="gpt-5.4-mini", input=question)
    return reply.output_text
