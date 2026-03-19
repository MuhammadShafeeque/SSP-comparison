"""
Reusable plotting helpers for SSP comparison.
"""
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np
import cartopy.crs as ccrs
import cartopy.feature as cfeature


def _add_map_features(ax):
    """Add coastlines and gridlines to a cartopy axis."""
    ax.coastlines(linewidth=0.5)
    gl = ax.gridlines(draw_labels=True, linewidth=0.3, alpha=0.5)
    gl.top_labels = False
    gl.right_labels = False


def map_panel(data_dict: dict, title: str = "", cmap: str = "RdBu_r",
              vmin=None, vmax=None, figsize=(14, 4)):
    """
    Side-by-side map panels.

    Parameters
    ----------
    data_dict : dict
        Keys are panel titles, values are 2-D arrays (lat × lon)
        with .lat and .lon coordinates (xarray DataArrays).
    """
    n = len(data_dict)
    fig, axes = plt.subplots(1, n, figsize=figsize,
                             subplot_kw={"projection": ccrs.PlateCarree()})
    if n == 1:
        axes = [axes]

    for ax, (label, da) in zip(axes, data_dict.items()):
        im = da.plot(ax=ax, transform=ccrs.PlateCarree(),
                     cmap=cmap, vmin=vmin, vmax=vmax,
                     add_colorbar=False)
        _add_map_features(ax)
        ax.set_title(label)

    fig.colorbar(im, ax=axes, orientation="horizontal",
                 fraction=0.05, pad=0.08)
    if title:
        fig.suptitle(title, fontsize=13, y=1.02)
    plt.tight_layout()
    return fig


def zonal_mean_profile(data_dict: dict, lat_name="lat", lev_name="lev",
                       title: str = "", cmap: str = "RdBu_r",
                       vmin=None, vmax=None, figsize=(14, 5)):
    """
    Latitude–pressure cross-section panels for zonal-mean data.
    """
    n = len(data_dict)
    fig, axes = plt.subplots(1, n, figsize=figsize)
    if n == 1:
        axes = [axes]

    for ax, (label, da) in zip(axes, data_dict.items()):
        lat = da[lat_name].values
        lev = da[lev_name].values
        im = ax.pcolormesh(lat, lev, da.values, cmap=cmap,
                           vmin=vmin, vmax=vmax, shading="auto")
        ax.invert_yaxis()
        ax.set_xlabel("Latitude (°N)")
        ax.set_ylabel("Pressure level")
        ax.set_title(label)

    fig.colorbar(im, ax=axes, orientation="vertical",
                 fraction=0.03, pad=0.04)
    if title:
        fig.suptitle(title, fontsize=13, y=1.02)
    plt.tight_layout()
    return fig


def time_series(data_dict: dict, ylabel: str = "", title: str = "",
                figsize=(10, 4)):
    """
    Simple line plot for 1-D time series (one line per dict entry).
    """
    fig, ax = plt.subplots(figsize=figsize)
    for label, da in data_dict.items():
        ax.plot(da.coords[da.dims[0]].values, da.values, label=label)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.legend()
    plt.tight_layout()
    return fig
