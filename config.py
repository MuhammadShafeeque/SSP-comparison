"""
Central configuration: data paths and constants for all IFS forcing inputs.
Edit DATA_ROOT if running from a different machine.
"""
from pathlib import Path
import os

# ── Data root ──────────────────────────────────────────────────────────────
# Local data mirror takes priority; falls back to the MN5 remote path.
_LOCAL_DATA = Path(__file__).resolve().parent / "data"
_REMOTE_DATA = Path("/gpfs/scratch/ehpc01/sbeyer/inproot/tco1279l137/ash2/data/ifsdata")

DATA_ROOT = _LOCAL_DATA if _LOCAL_DATA.exists() else _REMOTE_DATA

# SSPs available across the different forcing datasets
ALL_SSPS = ["SSP126", "SSP245", "SSP370", "SSP585"]

# ═══════════════════════════════════════════════════════════════════════════
# 1. AEROSOL CLIMATOLOGIES  (CAMS-extended MACv2-SP, scenario-dependent)
# ═══════════════════════════════════════════════════════════════════════════
AEROSOL_SSP_FILES = {
    "SSP126": DATA_ROOT / "aerosol_cams-extended-macv2sp-ssp126_climatology_CONFESS_1951-2100_4D.nc",
    "SSP245": DATA_ROOT / "aerosol_cams-extended-macv2sp-ssp245_climatology_CONFESS_1951-2100_4D.nc",
    "SSP370": DATA_ROOT / "aerosol_cams-extended-macv2sp-ssp370_climatology_CONFESS_1951-2100_4D.nc",
}

# Legacy / alternate aerosol climatology versions
AEROSOL_SSP370_LEGACY = DATA_ROOT / "aerosol_cams-macv2sp-ssp370_climatology_49r2_1850-2100_4D.nc"
AEROSOL_CONFESS_HIST = DATA_ROOT / "aerosols_CONFESS_1950_2015.nc"

# CAMS reference climatologies (scenario-independent)
AEROSOL_CAMS_CLIM = {
    "43R3_2D": DATA_ROOT / "aerosol_cams_climatology_43R3.nc",
    "43R3a_2D": DATA_ROOT / "aerosol_cams_climatology_43R3a.nc",
    "43R3_3D": DATA_ROOT / "aerosol_cams_climatology_43R3_3D.nc",
    "43r3_v2_3D": DATA_ROOT / "aerosol_cams_climatology_43r3_v2_3D.nc",
}

# Aerosol optical properties (RRTM look-up tables)
AEROSOL_RRTM = {
    "default": DATA_ROOT / "aerosol_ifs_rrtm.nc",
    "42R1": DATA_ROOT / "aerosol_ifs_rrtm_42R1.nc",
    "43R1": DATA_ROOT / "aerosol_ifs_rrtm_43R1.nc",
    "43R1a": DATA_ROOT / "aerosol_ifs_rrtm_43R1a.nc",
    "43R3": DATA_ROOT / "aerosol_ifs_rrtm_43R3.nc",
    "45R2": DATA_ROOT / "aerosol_ifs_rrtm_45R2.nc",
    "46R1": DATA_ROOT / "aerosol_ifs_rrtm_46R1.nc",
    "46R1_NI_AM": DATA_ROOT / "aerosol_ifs_rrtm_46R1_with_NI_AM.nc",
    "48R1": DATA_ROOT / "aerosol_ifs_rrtm_48R1.nc",
    "48R1_v2": DATA_ROOT / "aerosol_ifs_rrtm_48R1_v2.nc",
    "AB": DATA_ROOT / "aerosol_ifs_rrtm_AB.nc",
    "tegen": DATA_ROOT / "aerosol_ifs_rrtm_tegen.nc",
    "49R1": DATA_ROOT / "aerosol_ifs_49R1_20230119.nc",
    "49R1_MACv2SP": DATA_ROOT / "aerosol_ifs_49R1_MACv2SP.nc",
}

# Aerosol epoch-varying variables (differ between SSPs)
AEROSOL_EPOCH_VARS = [
    "Sulfates",
    "Nitrate_fine",
    "Nitrate_coarse",
    "Ammonium",
    "Organic_Matter_hydrophilic",
    "Organic_Matter_hydrophobic",
    "Black_Carbon_hydrophilic",
    "Black_Carbon_hydrophobic",
]

# Aerosol static variables (natural aerosols, same across SSPs)
AEROSOL_STATIC_VARS = [
    "Sea_Salt_bin1",
    "Sea_Salt_bin2",
    "Sea_Salt_bin3",
    "Mineral_Dust_bin1",
    "Mineral_Dust_bin2",
    "Mineral_Dust_bin3",
]

# ═══════════════════════════════════════════════════════════════════════════
# 2. OZONE SCENARIOS  (CMIP6 input4MIPs, UReading-CCMI, per-year files)
# ═══════════════════════════════════════════════════════════════════════════
OZONE_DIR = DATA_ROOT / "cmip6-ozone-scenarios"
OZONE_SSPS = ["SSP126", "SSP245", "SSP370"]

def ozone_file(ssp: str, year: int) -> Path:
    return OZONE_DIR / ssp / f"vmro3_input4MIPs_ozone_CMIP6_UReading-CCMI_{year}.nc"

# ═══════════════════════════════════════════════════════════════════════════
# 3. GREENHOUSE GAS TIMESERIES  (CMIP6, scenario-dependent)
# ═══════════════════════════════════════════════════════════════════════════
GHG_TIMESERIES = {
    "SSP126": DATA_ROOT / "greenhouse_gas_timeseries_CMIP6_SSP126_CFC11equiv_47r1.nc",
    "SSP245": DATA_ROOT / "greenhouse_gas_timeseries_CMIP6_SSP245_CFC11equiv_47r1.nc",
    "SSP370": DATA_ROOT / "greenhouse_gas_timeseries_CMIP6_SSP370_CFC11equiv_47r1.nc",
    "SSP585": DATA_ROOT / "greenhouse_gas_timeseries_CMIP6_SSP585_CFC11equiv_47r1.nc",
}

GHG_VARS = ["co2_vmr", "ch4_vmr", "n2o_vmr", "cfc11_vmr", "cfc12_vmr"]

# Legacy GHG timeseries (CMIP3 / CMIP5)
GHG_TIMESERIES_LEGACY = {
    "CMIP3_A1B": DATA_ROOT / "greenhouse_gas_timeseries_CMIP3_A1B_46r1.nc",
    "CMIP3_A2": DATA_ROOT / "greenhouse_gas_timeseries_CMIP3_A2_46r1.nc",
    "CMIP3_B1": DATA_ROOT / "greenhouse_gas_timeseries_CMIP3_B1_46r1.nc",
    "CMIP5_RCP3PD": DATA_ROOT / "greenhouse_gas_timeseries_CMIP5_RCP3PD_46r1.nc",
    "CMIP5_RCP45": DATA_ROOT / "greenhouse_gas_timeseries_CMIP5_RCP45_46r1.nc",
    "CMIP5_RCP6": DATA_ROOT / "greenhouse_gas_timeseries_CMIP5_RCP6_46r1.nc",
    "CMIP5_RCP85": DATA_ROOT / "greenhouse_gas_timeseries_CMIP5_RCP85_46r1.nc",
    "4xCO2": DATA_ROOT / "greenhouse_gas_timeseries_4xCO2_1800-2015.nc",
}

# GHG 3-D reference climatology (scenario-independent)
GHG_CLIMATOLOGY = {
    "46r1": DATA_ROOT / "greenhouse_gas_climatology_46r1.nc",
    "48r1": DATA_ROOT / "greenhouse_gas_climatology_48r1.nc",
}

# ═══════════════════════════════════════════════════════════════════════════
# 4. TOTAL SOLAR IRRADIANCE  (CMIP6, single file)
# ═══════════════════════════════════════════════════════════════════════════
TSI_FILE = DATA_ROOT / "total_solar_irradiance_CMIP6_47r1.nc"

# ═══════════════════════════════════════════════════════════════════════════
# 5. STRATOSPHERIC VOLCANIC AEROSOL AOD  (text table)
# ═══════════════════════════════════════════════════════════════════════════
STRAT_AEROSOL_AOD = DATA_ROOT / "cmip6_stratospheric_aerosol_aod_extend.dat"

# ═══════════════════════════════════════════════════════════════════════════
# 6. RADIATION TABLES  (scattering parameterisations, McICA)
# ═══════════════════════════════════════════════════════════════════════════
RADIATION = {
    "RADRRTM": DATA_ROOT / "RADRRTM",
    "RADSRTM": DATA_ROOT / "RADSRTM",
    "MCICA": DATA_ROOT / "MCICA",
    "mcica_gamma": DATA_ROOT / "mcica_gamma.nc",
    "mcica_lognormal": DATA_ROOT / "mcica_lognormal.nc",
    "baran_ice": DATA_ROOT / "baran_ice_scattering_rrtm.nc",
    "fu_ice": DATA_ROOT / "fu_ice_scattering_rrtm.nc",
    "slingo_droplet": DATA_ROOT / "slingo_droplet_scattering_rrtm.nc",
    "socrates_droplet": DATA_ROOT / "socrates_droplet_scattering_rrtm.nc",
    "es_droplet": DATA_ROOT / "es_droplet_scattering_rrtm.nc",
}

# ═══════════════════════════════════════════════════════════════════════════
# 7. LEGACY IFS BINARY CLIMATOLOGIES  (Fortran unformatted)
# ═══════════════════════════════════════════════════════════════════════════
LEGACY_CLIM = {
    "CO2": DATA_ROOT / "CO2CLIM",
    "CH4": DATA_ROOT / "CH4CLIM",
    "N2O": DATA_ROOT / "N2OCLIM",
    "NO2": DATA_ROOT / "NO2CLIM",
    "CCL4": DATA_ROOT / "CCL4CLIM",
    "C11": DATA_ROOT / "C11CLIM",
    "C12": DATA_ROOT / "C12CLIM",
    "C22": DATA_ROOT / "C22CLIM",
    "OZONE": DATA_ROOT / "OZOCLIM",
    "GCO2": DATA_ROOT / "GCO2CLIM",
    "GCH4": DATA_ROOT / "GCH4CLIM",
    "GOZO": DATA_ROOT / "GOZOCLIM",
    "MCO2": DATA_ROOT / "MCO2CLIM",
    "MCH4": DATA_ROOT / "MCH4CLIM",
    "MOZO": DATA_ROOT / "MOZOCLIM",
    "ECOZC": DATA_ROOT / "ECOZC",
}

# Legacy SO4 sulphate (decadal files)
SO4_OBS_YEARS = list(range(1920, 2000, 10))
SO4_A1B_YEARS = list(range(2000, 2110, 10))

def so4_file(source: str, year: int) -> Path:
    return DATA_ROOT / f"SO4_{source}{year}"

# ═══════════════════════════════════════════════════════════════════════════
# ANALYSIS PERIOD CONSTANTS
# ═══════════════════════════════════════════════════════════════════════════
FOCUS_YEAR_START = 2017
FOCUS_YEAR_END = 2025

# Aerosol epochs that bracket 2017-2025 (epoch 2015 ≈ 2013-2017, epoch 2020 ≈ 2018-2025)
AEROSOL_FOCUS_EPOCHS = [2015, 2020]

# Full list of aerosol epoch centre years
AEROSOL_ALL_EPOCHS = [
    1950, 1955, 1960, 1965, 1970, 1975, 1980, 1985, 1990, 1995,
    2000, 2005, 2010, 2015, 2020, 2030, 2040, 2050, 2060, 2070,
    2080, 2090, 2100,
]

# ── Output ─────────────────────────────────────────────────────────────────
PLOT_DIR = Path(__file__).resolve().parent / "plots"
PLOT_DIR.mkdir(exist_ok=True)
