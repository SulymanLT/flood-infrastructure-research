# Flood risk and transport infrastructure in Nigeria

**Sulyman Lukman Oluwatoyin** · Department of Railway Engineering, University of Abuja · [ORCID](https://orcid.org/0009-0009-7205-2823)

What can a satellite observation tell us about a flood at a river confluence? Near Lokoja, the year of the 2022 flood had the lowest annual local water balance in a seven-year record. Looking only at July through October placed it in the middle. The distinction matters because the Niger and Benue carry water from far beyond the local catchment.

![Annual precipitation, evapotranspiration and local water balance near Lokoja](lokoja-water/01_Annual_water_accounting.png)

## Six flood research pilots

Each repository includes a study protocol or methods description, source retrieval code, an aggregate results table and a figure that can be regenerated offline with `python check.py`. The full analyses require the source datasets.

| Research question | Case and evidence |
|---|---|
| [How much does hospital availability matter?](https://github.com/SulymanLT/FloodAccess-Africa-Europe) | Ahr Valley, Germany. Removing an evacuated hospital lengthened modeled routes for 14 of the 25 settlements still connected after screening roads for damage. |
| [Can a terrain threshold transfer between floods?](https://github.com/SulymanLT/Lokoja-Terrain-Flood-Footprint) | Lokoja, Nigeria. Thresholds fitted in 2012 and tested on a 2022 satellite footprint reveal a trade-off between capturing mapped cells and selecting unmarked terrain. |
| [When does an ensemble beat persistence?](https://github.com/SulymanLT/FloodForecast-Benchmark) | Upper Ohio basin, USA. Removing one forecast issue could reverse the September score comparison. |
| [How does response capacity change the value of a warning?](https://github.com/SulymanLT/FloodWarning-DecisionLab) | Four US gauges. Retrospective high-flow decisions under a shared limit on daily actions. |
| [Can satellite maps resolve conditions at a railway station?](https://github.com/SulymanLT/RailFlood-Intelligence) | Lidlington, England. The exclusion mask prevented classification within 240 m on three dates. |
| [How does modeled flood exposure vary across scenarios?](https://github.com/SulymanLT/FloodClimate-CMIP6) | Lokoja, Nigeria. A single climate-model chain, nine GIRI layers and 48 matched road comparisons. The road analysis uses archived intersections. |

## Independent studies

| Study | Evidence | Main result |
|---|---|---|
| [Lokoja water balance](lokoja-water/) | 84 months of CHIRPS and FAO WaPOR data | The 2022 annual residual was 258.09 mm. The July–October residual was 425.36 mm. |
| [Floodwater and vegetation](lokoja-cropland/) | Sentinel-1, WaPOR and ESA WorldCover | Cropland groups differed in productivity before the October comparison. Causal attribution remains open. |
| [Ilorin cropland](ilorin/) | Five WaPOR products across 13,290 qualifying cells | Estimated biomass water productivity averaged 1.893 kg/m³ in the central case. |

These studies grew out of training in WaPOR analysis and validation. Each folder contains a notebook, summary tables and two figures. The studies are independent analyses without peer review or field validation.

## Transport research

[Climate and infrastructure](climate/) describes the scope of a submitted study on flood vulnerability under CMIP6 scenarios. [Published research](publications/) pairs two journal articles with selected numerical results and checks.

## Reproduction

Run `python verify.py` from this directory with Python 3.10 or newer. The script uses only the standard library and works offline. It recalculates water balances from monthly data, compares vegetation anomalies, checks productivity sensitivity and tests results from both published studies. The checks use saved outputs and do not retrain models.

To repeat a satellite analysis, open the corresponding `analysis.ipynb` in [Google Colab](https://colab.research.google.com/), run the cells in order and supply your own Earth Engine project ID when prompted. Authentication and access to the source collections are required. Outputs go to temporary Colab storage unless you enable Drive saving. Compare the resulting tables with the saved CSVs. Source collections can change.

## Data and citation

The notebooks identify collection IDs, spatial filters and calculation steps. Sources include [FAO WaPOR](https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data/en/), [CHIRPS](https://www.chc.ucsb.edu/data/chirps), [HydroBASINS](https://www.hydrosheds.org/products/hydrobasins), [Sentinel-1](https://sentiwiki.copernicus.eu/web/s1-mission) and [ESA WorldCover](https://esa-worldcover.org/). Source providers retain their respective terms.

For published results cite the articles linked in [publications](publications/). For an independent analysis cite Sulyman Lukman Oluwatoyin, the study title, repository URL and the commit used.
