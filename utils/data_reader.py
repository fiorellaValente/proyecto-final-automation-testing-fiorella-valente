import csv
import json
from pathlib import Path


def read_users_csv(file_path="data/users.csv"):
    users = []

    path = Path(file_path)

    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            users.append(
                (
                    row["username"],
                    row["password"],
                    row["should_login"].lower() == "true",
                    row["description"]
                )
            )

    return users


def read_products_json(file_path="data/products.json"):
    path = Path(file_path)

    with path.open(encoding="utf-8") as file:
        return json.load(file)