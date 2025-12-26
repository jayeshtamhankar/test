from datetime import datetime, timezone
import time

# =========================================================
# CORE TIME SOURCES
# =========================================================

def now_utc() -> datetime:
    """Current UTC datetime (timezone-aware)"""
    return datetime.now(timezone.utc)


def now_local() -> datetime:
    """Current local datetime (naive)"""
    return datetime.now()


def epoch_seconds() -> int:
    """Current UNIX epoch time in seconds"""
    return int(time.time())


def epoch_milliseconds() -> int:
    """Current UNIX epoch time in milliseconds"""
    return int(time.time() * 1000)


# =========================================================
# STRING FORMATS (HUMAN READABLE)
# =========================================================

def fmt_iso(dt: datetime | None = None) -> str:
    """ISO 8601 format (UTC)"""
    dt = dt or now_utc()
    return dt.isoformat()


def fmt_datetime(dt: datetime | None = None) -> str:
    """YYYY-MM-DD HH:MM:SS"""
    dt = dt or now_local()
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def fmt_datetime_ms(dt: datetime | None = None) -> str:
    """YYYY-MM-DD HH:MM:SS.mmm"""
    dt = dt or now_local()
    return dt.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]


def fmt_time_only(dt: datetime | None = None) -> str:
    """HH:MM:SS"""
    dt = dt or now_local()
    return dt.strftime("%H:%M:%S")


def fmt_date_only(dt: datetime | None = None) -> str:
    """YYYY-MM-DD"""
    dt = dt or now_local()
    return dt.strftime("%Y-%m-%d")


# =========================================================
# FILE / SESSION SAFE FORMATS
# =========================================================

def fmt_filename_ts(dt: datetime | None = None) -> str:
    """
    Safe timestamp for filenames
    Example: 2025-12-22_21-45-03
    """
    dt = dt or now_local()
    return dt.strftime("%Y-%m-%d_%H-%M-%S")


def fmt_compact_ts(dt: datetime | None = None) -> str:
    """
    Compact timestamp
    Example: 20251222_214503
    """
    dt = dt or now_local()
    return dt.strftime("%Y%m%d_%H%M%S")


# =========================================================
# SCADA / SENSOR FRIENDLY
# =========================================================

def scada_timestamp() -> dict:
    """
    Standard SCADA timestamp bundle
    Useful for payloads
    """
    return {
        "epoch_sec": epoch_seconds(),
        "epoch_ms": epoch_milliseconds(),
        "iso_utc": fmt_iso(),
        "local": fmt_datetime()
    }


# =========================================================
# PARSING HELPERS
# =========================================================

def parse_iso(ts: str) -> datetime:
    """Parse ISO 8601 timestamp"""
    return datetime.fromisoformat(ts)


def parse_datetime(ts: str) -> datetime:
    """Parse YYYY-MM-DD HH:MM:SS"""
    return datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
