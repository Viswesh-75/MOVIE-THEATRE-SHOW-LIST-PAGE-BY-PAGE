"""Theatre show data and loading/validation functions."""

# Original theatre records are kept here so the project needs only three files.
# Format: ID | Movie | Screen | Time | Seat Class | Price | Available Seats
SHOW_DATA = """\
SH101 | Leo | Screen 1 | 09:30 AM | Gold | 250 | 42
SH102 | Leo | Screen 2 | 12:45 PM | Platinum | 380 | 18
SH103 | Dune Part Two | Screen 1 | 01:00 PM | Gold | 260 | 55
SH104 | Kalki 2898 AD | Screen 3 | 02:15 PM | Silver | 180 | 64
SH105 | Interstellar | Screen 2 | 04:00 PM | Platinum | 400 | 12
SH106 | Vikram | Screen 1 | 04:30 PM | Gold | 250 | 30
SH107 | Inside Out 2 | Screen 4 | 05:15 PM | Silver | 170 | 49
SH108 | Oppenheimer | Screen 3 | 06:00 PM | Gold | 270 | 25
SH109 | Salaar | Screen 2 | 07:15 PM | Platinum | 390 | 37
SH110 | Kung Fu Panda 4 | Screen 4 | 07:45 PM | Silver | 170 | 60
SH111 | Deadpool and Wolverine | Screen 1 | 08:00 PM | Platinum | 420 | 15
SH112 | Maharaja | Screen 3 | 09:15 PM | Gold | 240 | 44
SH113 | Stree 2 | Screen 2 | 10:15 PM | Gold | 250 | 29
SH114 | Inception | Screen 4 | 10:30 PM | Silver | 180 | 33
"""


def load_shows():
    """Convert the built-in show records into a list of dictionaries."""
    shows = []
    seen_ids = set()

    for line_no, raw_line in enumerate(SHOW_DATA.splitlines(), start=1):
        cleaned = raw_line.strip()
        if not cleaned:
            continue

        parts = [field.strip() for field in cleaned.split("|")]
        if len(parts) != 7:
            print(f"Skipping record {line_no}: expected 7 fields, got {len(parts)}.")
            continue

        show_id, movie, screen, show_time, seat_class, price_text, seats_text = parts

        if not all(parts):
            print(f"Skipping record {line_no}: fields cannot be empty.")
            continue
        if show_id in seen_ids:
            print(f"Skipping record {line_no}: duplicate show ID '{show_id}'.")
            continue

        try:
            price = int(price_text)
            seats_left = int(seats_text)
        except ValueError:
            print(f"Skipping record {line_no}: price and seats must be whole numbers.")
            continue

        if price < 0 or seats_left < 0:
            print(f"Skipping record {line_no}: price and seats cannot be negative.")
            continue

        shows.append({
            "id": show_id,
            "movie": movie,
            "screen": screen,
            "time": show_time,
            "seat_class": seat_class,
            "price": price,
            "seats_left": seats_left,
        })
        seen_ids.add(show_id)

    return shows
