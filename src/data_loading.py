"""
Data loading utilities for all IFS forcing input files.
"""
import xarray as xr
import numpy as np
import pandas as pd
from pathlib import Path

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import config


# ── Aerosol (CAMS-extended MACv2-SP, SSP-dependent) ───────────────────────

def load_aerosol(ssp: str, **kwargs) -> xr.Dataset:
    """Load a full aerosol climatology dataset for a given SSP."""
    path = config.AEROSOL_SSP_FILES[ssp]
    return xr.open_dataset(path, **kwargs)


def load_aerosol_pair(ssp_a: str = "SSP245", ssp_b: str = "SSP370",
                      **kwargs) -> dict[str, xr.Dataset]:
    """Load two SSP aerosol datasets and return as a dict."""
    return {ssp: load_aerosol(ssp, **kwargs) for ssp in [ssp_a, ssp_b]}


def load_aerosol_all(**kwargs) -> dict[str, xr.Dataset]:
    """Load all available SSP aerosol datasets."""
    return {ssp: load_aerosol(ssp, **kwargs) for ssp in config.AEROSOL_SSP_FILES}


def aerosol_diff(ds_a: xr.Dataset, ds_b: xr.Dataset,
                 variables: list[str] | None = None) -> xr.Dataset:
    """Compute ds_b – ds_a difference for selected aerosol variables."""
    if variables is None:
        variables = config.AEROSOL_EPOCH_VARS
    return ds_b[variables] - ds_a[variables]


# ── Ozone (CMIP6 input4MIPs, per-year files) ──────────────────────────────

def load_ozone_year(ssp: str, year: int, **kwargs) -> xr.Dataset:
    """Load a single-year ozone file."""
    path = config.ozone_file(ssp, year)
    return xr.open_dataset(path, **kwargs)


def load_ozone_multi(ssp: str, year_start: int, year_end: int,
                     **kwargs) -> xr.Dataset:
    """Load and concatenate ozone files for a range of years."""
    paths = [config.ozone_file(ssp, y) for y in range(year_start, year_end + 1)]
    return xr.open_mfdataset(paths, combine="by_coords", **kwargs)


def load_ozone_pair(year_start: int, year_end: int,
                    ssp_a: str = "SSP245", ssp_b: str = "SSP370",
                    **kwargs) -> dict[str, xr.Dataset]:
    """Load ozone for two SSPs over a year range."""
    return {
        ssp: load_ozone_multi(ssp, year_start, year_end, **kwargs)
        for ssp in [ssp_a, ssp_b]
    }


def ozone_diff(ds_a: xr.Dataset, ds_b: xr.Dataset) -> xr.DataArray:
    """Compute ds_b – ds_a difference for vmro3."""
    return ds_b["vmro3"] - ds_a["vmro3"]


# ── Greenhouse Gas Timeseries (CMIP6, SSP-dependent) ──────────────────────

def load_ghg_timeseries(ssp: str, **kwargs) -> xr.Dataset:
    """Load GHG timeseries for a given SSP."""
    path = config.GHG_TIMESERIES[ssp]
    return xr.open_dataset(path, **kwargs)


def load_ghg_all(**kwargs) -> dict[str, xr.Dataset]:
    """Load GHG timeseries for all available SSPs."""
    return {ssp: load_ghg_timeseries(ssp, **kwargs) for ssp in config.GHG_TIMESERIES}


def load_ghg_climatology(version: str = "48r1", **kwargs) -> xr.Dataset:
    """Load 3-D GHG reference climatology."""
    return xr.open_dataset(config.GHG_CLIMATOLOGY[version], **kwargs)


# ── Total Solar Irradiance ─────────────────────────────────────────────────

def load_tsi(**kwargs) -> xr.Dataset:
    """Load CMIP6 total solar irradiance timeseries."""
    return xr.open_dataset(config.TSI_FILE, **kwargs)


# ── Stratospheric Volcanic Aerosol AOD ─────────────────────────────────────

def load_strat_aerosol_aod() -> pd.DataFrame:
    """Load stratospheric aerosol AOD from fixed-width text table."""
    rows = []
    with open(config.STRAT_AEROSOL_AOD) as f:
        header_line = f.readline()  # skip title
        col_line = f.readline()     # skip column header
        for line in f:
            parts = line.split()
            if len(parts) >= 14:
                year = int(parts[0])
                lat = int(parts[1])
                months = [float(x) for x in parts[2:14]]
                rows.append({"year": year, "lat": lat, **{f"mon{m+1}": v for m, v in enumerate(months)}})
    return pd.DataFrame(rows)


# ── Radiation / scattering tables ──────────────────────────────────────────

def load_radiation_nc(name: str, **kwargs) -> xr.Dataset:
    """Load a NetCDF radiation/scattering table by name (see config.RADIATION)."""
    path = config.RADIATION[name]
    return xr.open_dataset(path, **kwargs)
