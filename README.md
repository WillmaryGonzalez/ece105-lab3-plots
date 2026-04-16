<!-- Create a README.md with these sections:
     1. Project title and one-sentence description
     2. Installation (activate ece105 conda env, pip install numpy matplotlib)
     3. Usage (python generate_plots.py)
     4. Example output (describe the three plots briefly)
     5. AI tools used and disclosure -->

# ECE105 Lab 3 Sensor Plots

Generate synthetic two-sensor temperature data and create a single figure with scatter, histogram, and box plot visualizations.

## Installation

Activate the `ece105` conda environment and install dependencies with conda or mamba.

```bash
conda activate ece105
mamba install numpy matplotlib
```

If you prefer conda instead of mamba:

```bash
conda activate ece105
conda install numpy matplotlib
```

## Usage

Run the script from the project root:

```bash
python generate_plots.py
```

## Example Output

The script writes one output image file:

- `sensor_analysis.png`

This figure contains three side-by-side plots:

- A scatter plot of Sensor A and Sensor B temperature readings versus time.
- An overlaid histogram of both sensor distributions with dashed lines marking each sensor mean.
- A side-by-side box plot for Sensor A and Sensor B with a dashed horizontal line showing the combined mean.

## AI tools used and disclosure

Copilot AI was used to generate code for creating various sensor plots based on a given intent comment and prompt. After AI generated
the code, I looked over it, made sure I understood each component (if I did not understand, I would also ask Copilot to explain the
given code), checked for any errors, and added it to my script.
