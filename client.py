import requests

BASE_URL = "http://127.0.0.1:8000"


# A function to call the API and return the response as JSON
def call_get(path: str, params: dict | None = None):
    url = f"{BASE_URL}{path}"
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    return r.json()


def _safe_int(value: str, default: int) -> int:
    """
    Convert a string to int; if empty/invalid, return default.
    """
    try:
        value = (value or "").strip()
        return int(value) if value else default
    except (TypeError, ValueError):
        return default


def main():
    # Choices for users to call different endpoints
    actions = {
        "1": ("Get all students (full objects)", lambda: call_get("/students")),
        "2": ("Get student names list", lambda: call_get("/students/names")),
        "3": ("Get youngest student", lambda: call_get("/students/youngest")),
        "4": ("Get oldest student", lambda: call_get("/students/oldest")),
        "5": ("Get grade 10 students (names)", lambda: call_get("/students/grade-10")),
        "6": ("Get stats (average grade)", lambda: call_get("/stats")),
        "7": ("Random number", None),
        "8": ("Generate password", None),
    }

    # Loop to interact with a user until he quits
    while True:
        print("\nChoose endpoint:")
        for k, (label, _) in actions.items():
            print(f"{k} - {label}")
        print("q - Quit")

        choice = input("Enter choice: ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            return

        try:
            if choice == "7":
                # If user input is invalid, fall back to defaults (1 and 100)
                min_raw = input("Min value (default 1): ")
                max_raw = input("Max value (default 100): ")
                min_val = _safe_int(min_raw, 1)
                max_val = _safe_int(max_raw, 100)
                data = call_get("/random-number", {"min": min_val, "max": max_val})

            elif choice == "8":
                # If user input is invalid, fall back to default (12)
                length_raw = input("Password length (default 12): ")
                length = _safe_int(length_raw, 12)
                data = call_get("/generate-password", {"length": length})

            elif choice in actions:
                data = actions[choice][1]()

            else:
                print("Invalid choice, try again.")
                continue

            print("\nResponse:")
            print(data)

        except requests.HTTPError as e:
            print(f"HTTP error: {e}")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()