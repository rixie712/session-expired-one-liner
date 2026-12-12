import os

LINE = (
    "Session expired. Log in again — after 3 hours in the ticket queue, "
    "your place has been generously donated to the person behind you."
)


def main():
    """Write the one-line expired-session notice where the judge reads it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
