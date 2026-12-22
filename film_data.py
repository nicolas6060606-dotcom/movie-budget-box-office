"""Shared snapshot definitions and screening rules for the TMDB analyses."""

import json

import numpy as np
import pandas as pd

from download_data import DATA_PATH, verify_snapshot


FIRST_YEAR, LAST_YEAR = 2000, 2015
AMOUNT_FLOOR = 1_000
TIER_NAMES = ["Q1", "Q2", "Q3", "Q4", "Q5"]


def load_records():
    """Verify the original CSV and prepare the fields used in the notebooks."""
    if not DATA_PATH.is_file():
        raise FileNotFoundError("Run python download_data.py from the project root first.")

    verify_snapshot(DATA_PATH.read_bytes())
    raw = pd.read_csv(DATA_PATH)
    columns = ["id", "title", "status", "release_date", "genres", "budget", "revenue", "vote_count"]
    records = raw[columns].rename(columns={"revenue": "gross"}).copy()
    records["release_year"] = pd.to_datetime(
        records["release_date"], format="%Y-%m-%d", errors="coerce"
    ).dt.year
    for field in ("budget", "gross"):
        records[field] = pd.to_numeric(records[field], errors="coerce")
    return raw, records


def unique_id_records(raw, records):
    unique = records.loc[~raw.duplicated() & records["id"].notna()].copy()
    if unique["id"].duplicated().any():
        raise ValueError("Conflicting TMDB IDs require manual review before analysis.")
    return unique


def dated_releases(unique):
    released = unique.loc[unique["status"].eq("Released") & unique["release_year"].notna()].copy()
    released["release_year"] = released["release_year"].astype(int)
    return released


def study_window(released):
    return released.loc[released["release_year"].between(FIRST_YEAR, LAST_YEAR)].copy()


def usable_amount(values, floor=AMOUNT_FLOOR):
    """Treat zero as unverified, including when no positive floor is specified."""
    return np.isfinite(values) & values.gt(0) & values.ge(floor)


def financial_values_usable(frame, floor=AMOUNT_FLOOR):
    return usable_amount(frame["budget"], floor) & usable_amount(frame["gross"], floor)


def genre_names(value):
    """Parse all snapshot genres, preserving an empty list if no genre is given."""
    return [item["name"] for item in json.loads(value)] if pd.notna(value) else []


def budget_quintiles(frame, *, retbins=False):
    """Use right-closed sample quintiles so equal budgets stay together."""
    return pd.qcut(frame["budget"], q=5, labels=TIER_NAMES, retbins=retbins)
