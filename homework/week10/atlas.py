
#!/usr/bin/env python
# coding: utf-8

# ## NC County Water-Land Atlas



import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MapPolygon, Ellipse
from matplotlib.backends.backend_pdf import PdfPages




# In[1]:


url_0 = "https://www2.census.gov/geo/tiger/GENZ2024/shp/"
url_county = "cb_2024_us_county_500k.zip"

counties = gpd.read_file(url_0 + url_county)

nc_counties = counties.to_crs(6543)

# Selecting North Carolina counties
nc_counties = counties.loc[counties["STATEFP"] == "37"].to_crs(6543).copy()

nc_counties = nc_counties.sort_values("NAME").reset_index(drop=True)

# Plot counties
nc_counties.plot(edgecolor="black", facecolor="white")
plt.show()


# In[2]:


# Sort counties alphabetically

nc_counties = nc_counties.sort_values(
    "NAME", ascending=True
).reset_index(drop=True)


# In[3]:


# County map function
def county_map(county, ax):

    # Select county
    selected = nc_counties[
        nc_counties["NAME"] == county
    ]

    # Plot county
    selected.plot(
        ax=ax,
        edgecolor="black",
        facecolor="#7b9b90"
    )

    ax.set_axis_off()


# In[4]:


# Locator map function
def locator_map(county, ax):

    # Select county
    selected = nc_counties[
        nc_counties["NAME"] == county
    ]

    # Plot NC counties
    nc_counties.plot(
        ax=ax,
        edgecolor="gray",
        facecolor="white"
    )

    # Highlight selected county
    selected.plot(
        ax=ax,
        edgecolor="black",
        facecolor="#7b9b90"
    )

    ax.set_axis_off()


# In[5]:


# County pie chart function
def county_pie(county, ax):

    # Get land and water area
    selected = nc_counties[
        nc_counties["NAME"] == county
    ]

    land = selected["ALAND"].iloc[0]
    water = selected["AWATER"].iloc[0]

    # Create pie chart
    ax.pie(
        [land, water],
        labels=["Land", "Water"],
        colors=["olivedrab", "steelblue"],
        autopct="%.1f%%",
        startangle=90
    )

    ax.set_title("Land and Water")


# In[6]:


# County information function
def county_info(county, ax):

    # Get land and water area
    selected = nc_counties[
        nc_counties["NAME"] == county
    ]

    land = selected["ALAND"].iloc[0]
    water = selected["AWATER"].iloc[0]

    # Land icon: mountains
    mountain = MapPolygon(
    [
        (0.02, 0.60),
        (0.09, 0.80),
        (0.14, 0.69),
        (0.19, 0.76),
        (0.25, 0.60)
    ],
    facecolor="olivedrab",
    transform=ax.transAxes
    )


    ax.add_patch(mountain)

    # Water icon
    lake = Ellipse(
    (0.13, 0.30),
    width=0.23,
    height=0.12,
    facecolor="steelblue",
    transform=ax.transAxes
    )


    ax.add_patch(lake)

    # Land information
    ax.text(
        0.32, 0.80,
        f"LAND\n{land / 1_000_000:,.2f} km²\n"
        f"{land / 2_589_988.110336:,.2f} square miles",
        transform=ax.transAxes,
        fontsize=14,
        color="olivedrab",
        va="top"
    )

    # Water information
    ax.text(
        0.32, 0.40,
        f"WATER\n{water / 1_000_000:,.2f} km²\n"
        f"{water / 2_589_988.110336:,.2f} square miles",
        transform=ax.transAxes,
        fontsize=14,
        color="steelblue",
        va="top"
    )

    ax.set_axis_off()


# In[7]:


# Create atlas pages
def county_figure(county, pdf):

    # Create figure
    fig = plt.figure(figsize=(12, 8))

    # Set positions for maps, charts, and information
    ax_county = fig.add_axes([0.05, 0.23, 0.55, 0.54])
    ax_locator = fig.add_axes([0.05, 0.08, 0.25, 0.12])
    ax_pie = fig.add_axes([0.65, 0.48, 0.30, 0.30])
    ax_info = fig.add_axes([0.65, 0.12, 0.30, 0.32])

    # Add maps, chart, and information
    county_map(county, ax_county)
    locator_map(county, ax_locator)
    county_pie(county, ax_pie)
    county_info(county, ax_info)

    # Atlas heading
    fig.text(
        0.05, 0.94,
        "NORTH CAROLINA / County Water-Land Atlas",
        fontsize=10,
        color="olivedrab"
    )

    # County name
    fig.text(
        0.05, 0.87,
        county + " County",
        fontsize=28,
        fontweight="bold"
    )

    # Source
    fig.text(
        0.05, 0.03,
        "Source: U.S. Census Bureau | Areas from ALAND and AWATER",
        fontsize=9,
        color="gray"
    )

    # Save figure to PDF
    pdf.savefig(fig)

    # Close figure
    plt.close(fig)


# In[8]:


# Generate complete atlas

# Generate PDF atlas
with PdfPages("NC_Counties.pdf") as pdf:

    for county in nc_counties["NAME"]:
        county_figure(county, pdf)



# In[9]:


# Check county data
print("Total counties:", len(nc_counties))

print(
    "Total land area (km²):",
    nc_counties["ALAND"].sum() / 1_000_000
)

print(
    "Total water area (km²):",
    nc_counties["AWATER"].sum() / 1_000_000
)



# In[10]:


# Select two counties
selected_counties = ["Durham", "Wake"]

# Generate two-page PDF
with PdfPages("NC_Selected_Counties.pdf") as pdf:

    for county in selected_counties:
        county_figure(county, pdf)
