"""Append-only request log of every calculator calculation (`bb_damage.calculation_log`).

One row per calculation the calculator runs (a 400 on bad input never reaches it): the
canonical calculator URL (the same query string the result cache keys on), whether the
result came from the cache, and how long the cache lookup + simulation took. Read by the
admin Damage page on editor.bloodngold.com (Requests, Requests/day). `requested_at` is
naive UTC (UTC_TIMESTAMP), like bb_seeds_log.search_log.searched_at.
"""
from engine.db import get_connection


def log_calculation(url, cache_hit, duration_ms):
    """Insert one calculation_log row."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                'INSERT INTO calculation_log (requested_at, url, cache_hit, duration_ms) '
                'VALUES (UTC_TIMESTAMP(), %s, %s, %s)',
                (url, cache_hit, duration_ms))
        conn.commit()
    finally:
        conn.close()
