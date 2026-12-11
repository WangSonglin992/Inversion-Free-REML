# CAU multi-trait REML benchmark data

[中文](README.zh-CN.md) · [CPU and GPU commands](commands.md)

Seven whole data sets cover growth, reproduction, and their joint analysis under `CAU-COMMON-MODELS-v1-20261030`. Each has paired stochastic AI-REML commands for the same additive ssGBLUP model.

- [Download and run](#download-and-run)
- [Model and record counts](#model-and-record-counts)
- [Relationship matrix scope](#relationship-matrix-scope)
- [Archive contents and checksums](#archive-contents-and-checksums)

## Download and run

1. Install the [IF-REML CPU package](../../README.md) for your platform. For GPU runs, install a compatible optional backend using the IF-REML release instructions.
2. [Download the CAU data bundles](https://github.com/WangSonglin992/Inversion-Free-REML/releases/tag/cau-20261030) and extract it in the IF-REML installation directory. It contains `cau-data/CAU00x/`.
3. Run that data set’s [CPU or GPU command](commands.md). GPU requests use stochastic trace probe solves on a supported device. Check the run diagnostic log for actual device selection and any CPU fallback before comparing times.

## Model and record counts

| Data set | Traits | Extra random effects | Records by trait | Fixed design ranks | Free covariance parameters |
| --- | --- | --- | --- | --- | ---: |
| CAU001 | AGE/BF | Litter | 11,587 / 11,587 | 71 / 71 | 9 |
| CAU002 | AGE/BF | Litter | 18,983 / 18,983 | 73 / 73 | 9 |
| CAU003 | AGE/BF | Litter | 30,000 / 30,000 | 76 / 76 | 9 |
| CAU004 | AGE/BF | Litter | 26,140 / 26,204 | 33 / 39 | 9 |
| CAU005 | TNB/NBA/LBW | Permanent environment (PE) | 21,680 / 21,680 / 21,680 | 36 / 36 / 36 | 18 |
| CAU006 | AGE/BF/TNB/NBA/LBW | Litter for growth, PE for reproduction | 15,314 / 15,348 / 14,652 / 14,652 / 14,652 | 33 / 39 / 36 / 36 / 36 | 33 |
| CAU007 | AGE/BF | None | 4,157 / 4,157 | 45 / 45 | 6 |

CAU001–003 use herd × year × season × sex contemporary groups. CAU004 and the growth traits in CAU006 use sex, strain, year × season, and the categorical number of live littermates. AGE adds continuous birth weight, and BF adds categorical birth parity. CAU005 and the reproduction traits in CAU006 use parity and year × season. CAU007 uses herd × year × season and sex. Every trait has its own intercept.

The animal covariance is full. Litter and PE have full covariance within their active traits. CAU006 has separate full residual blocks for growth and reproduction with cross-block covariance fixed at zero. The other models use full residual covariance. Separate records of the same animal stay separate, and reproductive zero values are retained. The [reference counts](observations.csv) also include the ABLUP and GBLUP cohorts.

## Relationship matrix scope

The published commands reproduce the trait definitions, fixed and random effects, covariance blocks, and ssGBLUP observation masks. They use the public IF-REML relationship builder, which aligns the scale and mean of genomic relationships to `A22` before applying the 95/5 blend. `--g-bending 0` turns off diagonal bending, and `--ped-gen 0` requests complete ancestry for the selected cohort. The common-model relationship formula uses `0.95 × Graw + 0.05 × A22` without affine alignment on the frozen full cohort. A strict comparison to results from that common relationship kernel requires the corresponding frozen kernel and an interface that accepts it.

## Archive contents and checksums

Each data archive contains the original `phenotype.csv`, `pedigree.csv`, the `genotype.bed/.bim/.fam` PLINK files, `groups.csv`, `eligibility.csv`, and the prepared `phenotype.ssgblup.csv` used by the commands. The prepared file appends the published contemporary group and applies the eligibility mask independently to each trait. Input order and record identifiers are preserved.

[Archive SHA-256 checksums](SHA256SUMS) · [Master input SHA-256 checksums](input_sha256.csv). To regenerate the prepared file with Python 3.10 or later, run `python prepare_cau_inputs.py cau-data/CAU001` from the directory containing the script and the extracted data, substituting the desired case.
