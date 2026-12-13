<!-- Rendered from tep.json; regenerate, do not edit. -->

# Development track TE: Tennessee Eastman simulation runs

Mean VUS-PR. Development data, made after every benchmark had been seen: not a held-out result. Series of one group are not independent, so the intervals are too narrow. Differences are to Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels; wins and losses beyond 0.01.

## Split dev: 60 series, metric on the points after the prefix

| Entry | Mean over series | Mean over faults | f01 (3) | f02 (3) | f03 (3) | f04 (3) | f05 (3) | f06 (3) | f07 (3) | f08 (3) | f09 (3) | f10 (3) | f11 (3) | f12 (3) | f13 (3) | f14 (3) | f15 (3) | f16 (3) | f17 (3) | f18 (3) | f19 (3) | f20 (3) | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PCA | 0.970 | 0.970 | 0.991 | 1.000 | 0.882 | 0.931 | 0.933 | 1.000 | 0.959 | 1.000 | 0.892 | 0.985 | 0.978 | 1.000 | 1.000 | 0.997 | 0.898 | 0.996 | 0.996 | 0.998 | 0.957 | 0.999 | +0.042 | +0.022 to +0.063 | 0.0109 | 23 / 8 |
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 0.966 | 0.966 | 0.942 | 0.880 | 0.980 | 0.780 | 0.908 | 1.000 | 0.882 | 1.000 | 0.985 | 0.996 | 0.986 | 1.000 | 1.000 | 1.000 | 0.986 | 0.998 | 0.999 | 1.000 | 1.000 | 0.997 | +0.038 | +0.013 to +0.067 | 0.5453 | 13 / 7 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 0.963 | 0.963 | 0.984 | 1.000 | 0.768 | 0.969 | 0.989 | 1.000 | 0.958 | 0.996 | 0.800 | 0.998 | 0.989 | 0.996 | 0.997 | 0.995 | 0.825 | 1.000 | 0.997 | 0.994 | 1.000 | 1.000 | +0.035 | +0.020 to +0.052 | 0.0266 | 22 / 5 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 0.962 | 0.962 | 0.941 | 0.873 | 0.941 | 0.826 | 0.901 | 1.000 | 0.910 | 1.000 | 0.948 | 0.984 | 0.986 | 1.000 | 1.000 | 1.000 | 0.941 | 0.989 | 0.999 | 1.000 | 1.000 | 0.999 | +0.034 | +0.012 to +0.060 | 0.1279 | 17 / 9 |
| Single model, prefix and later data scored apart | 0.962 | 0.962 | 0.938 | 0.873 | 0.941 | 0.827 | 0.901 | 1.000 | 0.910 | 1.000 | 0.948 | 0.984 | 0.986 | 1.000 | 1.000 | 1.000 | 0.941 | 0.989 | 0.999 | 1.000 | 1.000 | 0.999 | +0.034 | +0.012 to +0.060 | 0.1504 | 17 / 9 |
| Moving variance (96) | 0.937 | 0.937 | 0.961 | 0.879 | 0.879 | 0.865 | 0.919 | 0.804 | 0.923 | 1.000 | 0.874 | 0.982 | 0.977 | 0.976 | 1.000 | 0.997 | 0.903 | 0.994 | 0.991 | 0.876 | 0.957 | 0.994 | +0.010 | -0.015 to +0.036 | 0.9782 | 20 / 21 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 0.934 | 0.934 | 0.998 | 0.999 | 0.809 | 0.872 | 0.917 | 1.000 | 0.952 | 0.998 | 0.812 | 0.917 | 0.930 | 0.998 | 0.996 | 0.973 | 0.818 | 0.913 | 0.948 | 0.994 | 0.898 | 0.948 | +0.007 | -0.010 to +0.025 | 0.9648 | 22 / 22 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 0.928 | 0.928 | 0.942 | 0.955 | 0.684 | 0.818 | 0.869 | 1.000 | 0.884 | 1.000 | 0.679 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 | 0.724 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | +0.000 | -0.002 to +0.002 | 0.9624 | 4 / 2 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.928 | 0.928 | 0.938 | 0.942 | 0.684 | 0.836 | 0.869 | 1.000 | 0.885 | 1.000 | 0.682 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 | 0.718 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | | | | |
| Squared difference | 0.853 | 0.853 | 0.881 | 0.831 | 0.839 | 0.835 | 0.850 | 0.732 | 0.857 | 0.867 | 0.839 | 0.848 | 0.859 | 0.880 | 0.860 | 0.997 | 0.841 | 0.847 | 0.855 | 0.772 | 0.913 | 0.863 | -0.074 | -0.102 to -0.046 | 0.0001 | 10 / 44 |
| Constant score | 0.849 | 0.849 | 0.882 | 0.836 | 0.844 | 0.844 | 0.854 | 0.861 | 0.855 | 0.859 | 0.844 | 0.851 | 0.844 | 0.852 | 0.853 | 0.844 | 0.844 | 0.849 | 0.834 | 0.850 | 0.844 | 0.847 | -0.078 | -0.106 to -0.049 | 0.0001 | 9 / 47 |

