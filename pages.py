"""Pagination calculations, page display, and page navigation."""

import math

PAGE_SIZE = 10


def get_total_pages(total_items, page_size=PAGE_SIZE):
    """Return the number of pages required for the given number of items."""
    if page_size <= 0:
        raise ValueError("Page size must be greater than zero.")
    if total_items <= 0:
        return 0
    return math.ceil(total_items / page_size)


def get_page_items(shows, page_num, page_size=PAGE_SIZE):
    """Return only the records belonging to the requested 1-based page."""
    total_pages = get_total_pages(len(shows), page_size)
    if total_pages == 0:
        return []
    if not isinstance(page_num, int) or page_num < 1 or page_num > total_pages:
        raise ValueError(f"Page number must be between 1 and {total_pages}.")

    start_idx = (page_num - 1) * page_size
    end_idx = start_idx + page_size
    return shows[start_idx:end_idx]


def display_page(shows, page_num, page_size=PAGE_SIZE):
    """Display one page of theatre shows in a formatted table."""
    total_pages = get_total_pages(len(shows), page_size)
    if total_pages == 0:
        print("\nNo movie shows found in the records.")
        return

    items = get_page_items(shows, page_num, page_size)
    print(
        f"\n--- Page {page_num} of {total_pages} "
        f"(Showing {len(items)} of {len(shows)} shows) ---"
    )
    print(
        f"{'No.':<4} {'ID':<7} {'Movie':<24} {'Screen':<9} "
        f"{'Time':<10} {'Class':<10} {'Price':<9} {'Seats'}"
    )
    print("-" * 91)

    start_no = (page_num - 1) * page_size + 1
    for offset, show in enumerate(items):
        row_num = start_no + offset
        print(
            f"{row_num:<4} {show['id']:<7} {show['movie']:<24} "
            f"{show['screen']:<9} {show['time']:<10} "
            f"{show['seat_class']:<10} Rs.{show['price']:<6} "
            f"{show['seats_left']}"
        )


def step_page(current_page, total_pages, direction):
    """Move to the next or previous page without crossing page boundaries."""
    if total_pages <= 0:
        return 0, "No pages available."

    if direction == "next":
        if current_page >= total_pages:
            return current_page, f"Already on the last page (Page {total_pages} of {total_pages})."
        return current_page + 1, ""

    if direction == "prev":
        if current_page <= 1:
            return current_page, f"Already on the first page (Page 1 of {total_pages})."
        return current_page - 1, ""

    return current_page, "Unknown navigation direction."
