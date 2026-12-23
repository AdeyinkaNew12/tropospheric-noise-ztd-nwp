

# Analysis of Tropospheric Noise at Small Spatial Scales Based on GNSS Zenith Total Delay and Numerical Weather Prediction Models

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25545615.svg)](https://doi.org/10.5281/zenodo.25545615)

**Authors:** Adeyinka Olaseinde and James Maurer

## Overview

This repository provides the Python scripts, processed datasets, and computational workflow required to reproduce the manuscript analyses of Global Navigation Satellite System (GNSS) Zenith Total Delay (ZTD) residual variability using ERA5 and High-Resolution Rapid Refresh (HRRR) numerical weather prediction (NWP) products.

The complete workflow generates 26 manuscript-related outputs, comprising seven main figures, one supplementary figure, nine supplementary table files, and nine analysis CSV files.

A versioned release of the code and data is permanently archived on Zenodo to support reproducibility, long-term accessibility, and formal citation.

**Archived release:** v1.0.1  
**DOI:** https://doi.org/10.5281/zenodo.25545615

## Repository Contents

- `scripts/` — Python scripts for statistical analyses, figure generation, supplementary tables, and workflow execution.
- `data/Supplement_Original_Data/` — Processed ERA5 and HRRR datasets and verified GNSS station metadata.
- `requirements.txt` — Python package dependencies.
- `README.md` — Documentation and reproduction instructions.
- `.gitignore` — Excludes generated outputs and temporary files.
- `LICENSE` — Repository licensing information.

Generated manuscript outputs are intentionally excluded from the GitHub repository and can be reproduced using the provided workflow.

## Software Requirements

Python 3.11 or newer is recommended.

The principal Python dependencies include:

- NumPy
- Pandas
- Matplotlib
- SciPy
- Scikit-learn
- Cartopy
- PyProj
- python-docx
- openpyxl

All required Python packages are specified in `requirements.txt`.

## Reproducing the Manuscript Results

### 1. Clone the repository

```bash
git clone https://github.com/AdeyinkaNew12/tropospheric-noise-ztd-nwp.git
cd tropospheric-noise-ztd-nwp
```

### 2. Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

### 3. Execute the complete workflow

```bash
python3 scripts/run_all.py
```

The workflow executes the manuscript analysis scripts and organizes the generated figures, supplementary tables, and analysis files into their corresponding output directories.

For version-specific reproducibility, use the archived v1.0.1 release available through Zenodo.

## Generated Outputs

Upon successful execution, the workflow generates the following outputs:

| Output directory or file | Description | Number of files |
|---|---|---:|
| `manuscript_outputs/Main_Figures/` | Main manuscript figures | 7 |
| `manuscript_outputs/Supplementary_Figures/` | Supplementary figure | 1 |
| `manuscript_outputs/Supplementary_Tables/` | Supplementary tables | 9 |
| `manuscript_outputs/Analysis_CSVs/` | Supporting analysis datasets | 9 |
| **Total manuscript outputs** | | **26** |

An additional verification report is generated at:

`manuscript_outputs/OUTPUT_VERIFICATION_REPORT.csv`

This report is separate from the 26 manuscript-related output files.

## Main Figures

| Figure | Description |
|---|---|
| Figure 1 | Global distribution of GNSS stations |
| Figure 2 | ERA5 GNSS–NWP ZTD comparison |
| Figure 3 | ERA5 ZTD residual time series |
| Figure 4 | HRRR GNSS–NWP ZTD comparison |
| Figure 5 | HRRR ZTD residual time series |
| Figure 6 | Spatial variability of ZTD residuals |
| Figure 7 | Temporal variability of ZTD residuals |

## Supplementary Figure

**Figure S8:** Topographic maps of the GNSS station study regions.

## Supplementary Tables and Analysis Files

The workflow generates supplementary tables and supporting analysis datasets, including:

- GNSS station metadata.
- Station-spacing statistics.
- Observation summaries.
- Station-level statistical metrics.
- Spatial and temporal variability results.
- Numerical weather prediction model comparison results.

## Input Data

The processed ERA5 and HRRR datasets and associated GNSS station metadata required for the manuscript analyses are provided in:

`data/Supplement_Original_Data/`

The computational workflow uses repository-relative paths and does not require access to the authors' original local directories.

## Reproducibility and Verification

- The complete workflow passed a clean Git-snapshot execution test using an existing Python environment.
- Generated figures, tables, and analysis files are stored locally and excluded from version control.
- The supplementary topographic figure may require internet access to retrieve terrain imagery.
- Installation of all dependencies in a fresh computing environment has not yet been independently verified.
- The archived Zenodo release provides a fixed, version-specific record of the code and data used for reproducibility.

## Code and Data Availability

The source code and processed datasets are publicly available through GitHub and archived on Zenodo.

- **GitHub repository:** https://github.com/AdeyinkaNew12/tropospheric-noise-ztd-nwp
- **Zenodo archive:** https://doi.org/10.5281/zenodo.25545615
- **Archived version:** v1.0.1

The Zenodo archive provides a persistent digital object identifier (DOI) for long-term accessibility and citation.

## Citation

If you use the code or datasets provided in this repository, please cite the archived release:

Olaseinde A, Maurer J (2026) Analysis of tropospheric noise at small spatial scales based on GNSS zenith total delay and numerical weather prediction models: code and data (version v1.0.1). Zenodo. https://doi.org/10.5281/zenodo.25545615

## Repository Maintainer

**Adeyinka Olaseinde**  
Department of Geological Sciences  
The University of Alabama  
Tuscaloosa, Alabama, USA

## License

See the [LICENSE](LICENSE) file for applicable licensing terms.
