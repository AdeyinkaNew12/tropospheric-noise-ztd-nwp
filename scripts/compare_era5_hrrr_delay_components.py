"""Comparison of ERA5 and HRRR zenith delay components."""

import subprocess
from io import StringIO
from pathlib import Path

import numpy as np
import pandas as pd

DATA_COMMIT = "004aabb11201fb03859f74f25bf5dc8edfb13409"
DATA_DIR = "data/Supplement_Original_Data"
SITES = ["California", "Rolla"]
GNSS_TOL_MM = 0.001

DELAY_COLS = [
    "ZTD",
    "sigZTD",
    "wetDelay",
    "hydroDelay",
    "totalDelay",
    "Residual",
]

RESULT_COLS = [
    "dZHD",
    "dZWD",
    "dZTD",
    "Bias_ERA5",
    "Bias_HRRR",
    "Bias_difference",
]


def load_data(model, site):
    path = f"{DATA_DIR}/{model}_{site}.csv"

    content = subprocess.check_output(
        ["git", "show", f"{DATA_COMMIT}:{path}"],
        text=True,
    )

    df = pd.read_csv(StringIO(content))
    df.columns = df.columns.str.strip()
    df = df.rename(columns={"GPS-ZTD": "ZTD"})

    df["ID"] = df["ID"].astype("string").str.strip().str.upper()

    df["Date"] = pd.to_datetime(
        df["Date"].astype(str),
        format="%Y%m%d",
        errors="coerce",
    )

    df["Datetime"] = pd.to_datetime(
        df["Date"].dt.strftime("%Y-%m-%d")
        + " "
        + df["Time"].astype(str),
        errors="coerce",
    )

    for col in DELAY_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(
        subset=[
            "ID",
            "Datetime",
            "ZTD",
            "wetDelay",
            "hydroDelay",
            "totalDelay",
            "Residual",
        ]
    ).copy()

    if df.duplicated(["ID", "Datetime"]).any():
        raise ValueError(f"Duplicate observations: {model}, {site}")

    delay_error = (
        df["totalDelay"]
        - df["hydroDelay"]
        - df["wetDelay"]
    ) * 1000

    residual_error = (
        df["ZTD"]
        - df["totalDelay"]
        - df["Residual"]
    ) * 1000

    print(f"\n{model} - {site}")
    print("Valid observations:", len(df))
    print("Stations:", df["ID"].nunique())
    print("Maximum delay closure error (mm):", delay_error.abs().max())
    print("Maximum residual closure error (mm):", residual_error.abs().max())

    return df[["ID", "Datetime"] + DELAY_COLS]


def component_contributions(df):
    hydro = df["dZHD"].mean()
    wet = df["dZWD"].mean()
    total = df["dZTD"].mean()

    if abs(total) > 1e-8:
        print(f"Hydrostatic contribution (%): {100 * hydro / total:.2f}")
        print(f"Wet contribution (%): {100 * wet / total:.2f}")


def compare_models(site):
    era5 = load_data("ERA5", site)
    hrrr = load_data("HRRR", site)

    df = era5.merge(
        hrrr,
        on=["ID", "Datetime"],
        how="inner",
        suffixes=("_ERA5", "_HRRR"),
        validate="one_to_one",
    )

    if df.empty:
        raise ValueError(f"No matched observations: {site}")

    df["Site"] = site

    print(f"\n{site}")
    print("Matched observations:", len(df))
    print("Unmatched ERA5 observations:", len(era5) - len(df))
    print("Unmatched HRRR observations:", len(hrrr) - len(df))

    df["GNSS_difference_mm"] = (
        df["ZTD_ERA5"] - df["ZTD_HRRR"]
    ) * 1000

    df["GNSS_consistent"] = (
        df["GNSS_difference_mm"].abs() <= GNSS_TOL_MM
    )

    inconsistent = df.loc[~df["GNSS_consistent"]]

    print("Inconsistent GNSS observations:", len(inconsistent))

    if not inconsistent.empty:
        print(
            inconsistent[
                [
                    "ID",
                    "Datetime",
                    "ZTD_ERA5",
                    "ZTD_HRRR",
                    "sigZTD_ERA5",
                    "sigZTD_HRRR",
                    "GNSS_difference_mm",
                ]
            ].to_string(index=False)
        )

    # ERA5 minus HRRR delay components (mm).
    df["dZHD"] = (
        df["hydroDelay_ERA5"] - df["hydroDelay_HRRR"]
    ) * 1000

    df["dZWD"] = (
        df["wetDelay_ERA5"] - df["wetDelay_HRRR"]
    ) * 1000

    df["dZTD"] = (
        df["totalDelay_ERA5"] - df["totalDelay_HRRR"]
    ) * 1000

    df["Bias_ERA5"] = df["Residual_ERA5"] * 1000
    df["Bias_HRRR"] = df["Residual_HRRR"] * 1000

    df["Bias_difference"] = df["Bias_HRRR"] - df["Bias_ERA5"]

    print("\nDelay component statistics (mm):")
    print(
        df[RESULT_COLS]
        .agg(["mean", "median", "std", "min", "max"])
        .T.round(3)
        .to_string()
    )

    station_summary = df.groupby("ID").agg(
        N=("dZTD", "size"),
        dZHD=("dZHD", "mean"),
        dZWD=("dZWD", "mean"),
        dZTD=("dZTD", "mean"),
        ERA5_bias=("Bias_ERA5", "mean"),
        HRRR_bias=("Bias_HRRR", "mean"),
        Bias_difference=("Bias_difference", "mean"),
    )

    print("\nStation-level statistics (mm):")
    print(station_summary.round(3).to_string())

    closure = df["dZTD"] - df["dZHD"] - df["dZWD"]

    print("\nMaximum component closure error (mm):", closure.abs().max())

    component_contributions(df)

    # Sensitivity analysis using consistent GNSS observations.
    consistent = df.loc[df["GNSS_consistent"]]

    print("\nGNSS-consistent observations:", len(consistent))

    if not consistent.empty:
        print(
            consistent[RESULT_COLS]
            .mean()
            .round(3)
            .to_string()
        )

        component_contributions(consistent)

    return df


def summarize_results(df):
    print("\nCombined results")
    print("Matched observations:", len(df))
    print(
        "Matched stations:",
        df[["Site", "ID"]].drop_duplicates().shape[0],
    )

    print("\nSite-level means (mm):")
    print(
        df.groupby("Site")[RESULT_COLS]
        .mean()
        .round(3)
        .to_string()
    )

    print("\nPooled observation-level means (mm):")
    print(df[RESULT_COLS].mean().round(3).to_string())

    component_contributions(df)

    consistent = df.loc[df["GNSS_consistent"]]

    print("\nGNSS-consistent observations:", len(consistent))

    print(
        consistent.groupby("Site")[RESULT_COLS]
        .mean()
        .round(3)
        .to_string()
    )


def inspect_vertical_grids():
    try:
        import RAiDER
        from RAiDER.models.era5 import ERA5
        from RAiDER.models.hrrr import HRRR
    except ImportError:
        print("\nRAiDER unavailable; vertical grid inspection skipped.")
        return

    print("\nRAiDER vertical grid definitions")
    print("RAiDER location:", RAiDER.__file__)

    package_path = Path(RAiDER.__file__).resolve().parent

    try:
        commit = subprocess.check_output(
            ["git", "-C", str(package_path), "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()

        print("RAiDER commit:", commit)

        status = subprocess.check_output(
            ["git", "-C", str(package_path), "status", "--short"],
            text=True,
        ).strip()

        print("RAiDER working-tree status:", status or "Clean")

    except subprocess.CalledProcessError:
        print("RAiDER Git commit unavailable.")

    records = []

    for model in [ERA5(), HRRR()]:
        z = np.asarray(model._zlevels, dtype=float)

        records.append(
            {
                "Model": type(model).__name__,
                "Grid_levels": len(z),
                "Minimum_height_m": np.nanmin(z),
                "Maximum_height_m": np.nanmax(z),
                "Maximum_height_km": np.nanmax(z) / 1000,
            }
        )

    summary = pd.DataFrame(records).set_index("Model")

    print(summary.round(3).to_string())

    difference = (
        summary.loc["ERA5", "Maximum_height_km"]
        - summary.loc["HRRR", "Maximum_height_km"]
    )

    print(f"\nDifference in upper grid boundaries (km): {difference:.3f}")


def main():
    print("Dataset commit:", DATA_COMMIT)
    print("NumPy version:", np.__version__)
    print("Pandas version:", pd.__version__)

    results = [compare_models(site) for site in SITES]

    combined = pd.concat(results, ignore_index=True)

    summarize_results(combined)
    inspect_vertical_grids()


if __name__ == "__main__":
    main()
