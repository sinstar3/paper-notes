# Installation & Environment

This project requires MATLAB (R2021a or higher) to run. No additional toolboxes or packages are necessary.

# Repository & Running the Code

All necessary source code and sample data are already included in the repository. Users do not need to download or prepare any external datasets.

## 1. Open MATLAB

Launch MATLAB and change the current folder to the directory where the source code is located:

```cd 'path_to_downloaded_folder'```

Example:

```cd 'C:\Users\YourName\Documents\MyProject'```

## 2. Run the Code

In the MATLAB Command Window, run the following command:

``` run ```

The code will automatically:

- Load the embedded sample data
- Perform clustering analysis
- Save results

---
# Input Data

- The sample dataset (`BDGP_4view_Per0.1.mat`) is already included in the code.
- No additional input files are required.
- To use custom data, modify the following variables in the script:
    - `dataname`
    - `numname`

---
# Output

- Results are saved automatically in the result folder in .mat format.
- Key evaluation metrics include:
    - **Accuracy (ACC)**
    - **Normalized Mutual Information (NMI)**
    - **Purity**

Example output:

```0.85 / 0.72 / 0.88```

---
# Notes

- The code automatically tests various combinations of parameters (`lambda1`, `lambda2`) to find the best clustering performance.
- The process is fully automated and requires no additional setup from the user.
- For larger datasets or longer experiments, execution time may vary depending on your system performance.