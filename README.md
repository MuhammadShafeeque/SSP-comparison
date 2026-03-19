# SSP Forcing Comparison: IFS-FESOM Storylines

Comparison of all IFS input forcing datasets across Shared Socioeconomic Pathways (SSP1-2.6, SSP2-4.5, SSP3-7.0, SSP5-8.5), used to drive IFS-FESOM climate model simulations.

## Data Sources

All data resides on MareNostrum5 at:

```
/gpfs/scratch/ehpc01/sbeyer/inproot/tco1279l137/ash2/data/ifsdata/
```

### 1. Aerosol Climatologies (SSP-dependent)

CAMS-extended MACv2-SP 4D aerosol climatologies (SSP126, SSP245, SSP370):

| SSP | File | Size |
|-----|------|------|
| SSP126 | `aerosol_cams-extended-macv2sp-ssp126_climatology_CONFESS_1951-2100_4D.nc` | 1.4 GB |
| SSP245 | `aerosol_cams-extended-macv2sp-ssp245_climatology_CONFESS_1951-2100_4D.nc` | 1.4 GB |
| SSP370 | `aerosol_cams-extended-macv2sp-ssp370_climatology_CONFESS_1951-2100_4D.nc` | 1.4 GB |

- **Dimensions**: epoch (23) × month (12) × lev (21) × lat (61) × lon (120)
- **Epoch-varying variables**: Sulfates, Nitrate (fine/coarse), Ammonium, Organic_Matter (hydrophilic/hydrophobic), Black_Carbon (hydrophilic/hydrophobic)
- **Static variables**: Sea_Salt (3 bins), Mineral_Dust (3 bins)
- **Units**: kg/kg (mass mixing ratio)

Also available: legacy `aerosol_cams-macv2sp-ssp370_climatology_49r2_1850-2100_4D.nc`, historical `aerosols_CONFESS_1950_2015.nc`, CAMS reference climatologies (43R3 2D/3D), and aerosol RRTM optical property files for multiple IFS cycles.

### 2. Ozone Scenarios (SSP-dependent)

CMIP6 input4MIPs ozone (UReading-CCMI), per-year files for SSP126, SSP245, SSP370:

```
cmip6-ozone-scenarios/{SSP126,SSP245,SSP370}/vmro3_input4MIPs_ozone_CMIP6_UReading-CCMI_<YEAR>.nc
```

- **Dimensions**: time (14) × plev (66) × lat (96) × lon (144)
- **Variable**: `vmro3` — mole fraction of ozone in air (mole mole⁻¹)
- **Temporal**: Monthly, 250 files per SSP (1850–2099), ~43 MB each

### 3. Greenhouse Gas Timeseries (SSP-dependent)

CMIP6 global/annual-mean GHG concentrations for SSP126, SSP245, SSP370, SSP585:

| File pattern | Variables |
|---|---|
| `greenhouse_gas_timeseries_CMIP6_SSP{126,245,370,585}_CFC11equiv_47r1.nc` | CO₂, CH₄, N₂O, CFC-11 equiv., CFC-12 |

- **Dimension**: time (2501 years, 0–2500 CE)
- **Units**: volume mixing ratio (mole/mole)

Also available: CMIP3/CMIP5 legacy scenarios, 4×CO₂ experiment, and 3-D GHG reference climatologies.

### 4. Total Solar Irradiance (scenario-independent)

`total_solar_irradiance_CMIP6_47r1.nc` — SOLARIS-HEPPA annual-mean TSI at 1 AU.

- **Dimension**: time (450 years)
- **Variable**: `tsi` (W m⁻²)

### 5. Stratospheric Volcanic Aerosol AOD (scenario-independent)

`cmip6_stratospheric_aerosol_aod_extend.dat` — latitude × month × year text table of stratospheric aerosol optical depth.

### 6. Radiation & Scattering Tables (scenario-independent)

- Binary radiation data: `RADRRTM`, `RADSRTM`, `MCICA`
- Ice scattering: `baran_ice_scattering_rrtm.nc`, `fu_ice_scattering_rrtm.nc`
- Droplet scattering: `slingo_droplet_scattering_rrtm.nc`, `socrates_droplet_scattering_rrtm.nc`, `es_droplet_scattering_rrtm.nc`
- Monte Carlo cloud overlap: `mcica_gamma.nc`, `mcica_lognormal.nc`

### 7. Legacy IFS Binary Climatologies

Fortran unformatted binary files: `CO2CLIM`, `CH4CLIM`, `N2OCLIM`, `NO2CLIM`, `CCL4CLIM`, `C11CLIM`, `C12CLIM`, `C22CLIM`, `OZOCLIM`, and their gradient/mean variants (`GCO2CLIM`, `MCO2CLIM`, etc.). Legacy decadal SO₄ files: `SO4_OBS{1920..1990}`, `SO4_A1B{2000..2100}`.

## Repository Structure

```
SSP-comparison/
├── README.md
├── environment.yml              # Conda environment
├── config.py                    # ALL data paths and constants
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── data_loading.py          # Loaders for every forcing type
│   └── plotting.py              # Reusable map/profile/timeseries plots
├── notebooks/
│   ├── 01_aerosol_comparison.ipynb    # Aerosol SSP comparison
│   ├── 02_ozone_comparison.ipynb      # Ozone SSP comparison
│   ├── 03_ghg_comparison.ipynb        # GHG concentration comparison
│   └── 04_solar_volcanic.ipynb        # TSI & stratospheric volcanic AOD
└── plots/                       # Output figures (gitignored)
```

## Quick Start

```bash
# 1. Create environment
conda env create -f environment.yml
conda activate ssp-comparison

# 2. Edit config.py DATA_ROOT if needed

# 3. Run notebooks
jupyter lab notebooks/
```

## Requirements

- Python ≥ 3.10
- xarray, netCDF4, dask, matplotlib, cartopy, numpy, scipy, jupyterlab
