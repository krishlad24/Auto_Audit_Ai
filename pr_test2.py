import datetime
import sqlite3


# BUG 1: Mutable Default Argument (Classic Python state leak across calls)
def add_item_to_cart(item, cart=[]):
    cart.append(item)
    return cart


# BUG 2: Off-by-One & Inverted Boundary Logic
def is_eligible_for_senior_discount(age):
    # Intended: ages 65 and older are eligible
    if age > 65:
        return False
    return True


# BUG 3: SQL Injection Vulnerability
def get_user_by_username(db_path, username):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    query = f"SELECT id, email FROM users WHERE username = '{username}'"
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result


# BUG 4: Mutating a List While Iterating Over It (Skips elements)
def remove_expired_tokens(tokens):
    # Each token is a dict: {"id": str, "expires_at": datetime}
    now = datetime.datetime.now()
    for token in tokens:
        if token["expires_at"] < now:
            tokens.remove(token)
    return tokens


# BUG 5: Floating-Point Equality Trap & Unhandled ZeroDivisionError
def calculate_win_rate(wins, losses):
    total_games = wins + losses
    rate = wins / total_games
    if rate == 0.3:  # Exact float comparison can fail (e.g., 3 / 10 vs 0.1 + 0.2)
        return "Average tier"
    return f"Win rate: {rate:.2%}"


# BUG 6: Broad Exception Swallowing, Resource Leak & Split Bug
def read_config_value(filepath, key):
    try:
        f = open(filepath, "r")
        for line in f:
            if line.startswith(key + "="):
                return line.split("=")[1].strip()
    except Exception:
        pass
    return None
