import json
import time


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


def time_search(record_count, file="database"):
    """Time a search that must scan every record."""
    start = time.perf_counter()

    try:
        db_get("missing", file)
    except KeyError:
        pass

    return time.perf_counter() - start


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

    print("\nRead benchmark (missing key, worst-case scan):")

    for record_count in (10_000, 20_000):
        benchmark_file = f"benchmark_{record_count}"

        with open(benchmark_file, "w") as database:
            for index in range(record_count):
                database.write(f"{index},{json.dumps({'index': index})}\n")

        elapsed = time_search(record_count, benchmark_file)
        print(f"{record_count:,} records: {elapsed:.6f} seconds")