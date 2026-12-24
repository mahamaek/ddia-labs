import json


def db_set(key, value, file="database"):
    """Append key and JSON value to the database."""
    with open(file, "a") as database:
        database.write(f"{key},{json.dumps(value)}\n")


def db_get(key, file="database"):
    """Get the latest JSON value for key."""
    try:
        with open(file, "r") as database:
            records = database.readlines()
    except FileNotFoundError:
        raise KeyError(key)

    for record in reversed(records):
        stored_key, _, value = record.rstrip("\n").partition(",")
        if stored_key == str(key):
            return json.loads(value)

    raise KeyError(key)


if __name__ == "__main__":
    database_file = "database"

    # Numeric-looking keys
    db_set("123", {"name": "Ada"}, database_file)
    db_set("456", ["apple", "banana"], database_file)
    db_set("123", {"name": "Grace"}, database_file)

    print(db_get("123", database_file))
    print(db_get("456", database_file))

    try:
        db_get("789", database_file)
    except KeyError:
        print("Key '789' was not found")