# CAU CPU / GPU commands

[English](README.md) · [中文](README.zh-CN.md)

[CAU001](#cau001) · [CAU002](#cau002) · [CAU003](#cau003) · [CAU004](#cau004) · [CAU005](#cau005) · [CAU006](#cau006) · [CAU007](#cau007)

Run from the IF-REML installation directory after extracting the data archives there. Each archive creates `cau-data/CAU00x/`. On Windows PowerShell, replace `./bin/ifreml` with `.\bin\ifreml.exe`. Each command is on a single line so the options can be copied to either shell.

在 IF-REML 安装目录解压数据包并运行命令。Windows PowerShell 中把 `./bin/ifreml` 换成 `.\bin\ifreml.exe`。每组的第一条使用 CPU，第二条通过 `--gpu` 请求 GPU 探针求解。两条使用相同的模型、随机种子与线程上限，结果分别写入 `results/` 下的 CPU 和 GPU 前缀。

All examples use additive multi-trait ssGBLUP with stochastic AI-REML. Read the [relationship matrix scope](README.md#relationship-matrix-scope) before comparing against the common-model benchmark.

## CAU001

AGE/BF

**CPU**

```bash
./bin/ifreml --pheno cau-data/CAU001/phenotype.ssgblup.csv --pedigree cau-data/CAU001/pedigree.csv --bed cau-data/CAU001/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 8 9 --fix 10 10 --random 6 6 --random-effect-names litter --random-covariance-structure litter full --mode AI --trace random --ai-seed 20260725 --threads 16 --out results/CAU001-ssgblup-cpu
```

**GPU**

```bash
./bin/ifreml --pheno cau-data/CAU001/phenotype.ssgblup.csv --pedigree cau-data/CAU001/pedigree.csv --bed cau-data/CAU001/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 8 9 --fix 10 10 --random 6 6 --random-effect-names litter --random-covariance-structure litter full --mode AI --trace random --ai-seed 20260725 --threads 16 --gpu --out results/CAU001-ssgblup-gpu
```

## CAU002

AGE/BF

**CPU**

```bash
./bin/ifreml --pheno cau-data/CAU002/phenotype.ssgblup.csv --pedigree cau-data/CAU002/pedigree.csv --bed cau-data/CAU002/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 8 9 --fix 10 10 --random 6 6 --random-effect-names litter --random-covariance-structure litter full --mode AI --trace random --ai-seed 20260725 --threads 16 --out results/CAU002-ssgblup-cpu
```

**GPU**

```bash
./bin/ifreml --pheno cau-data/CAU002/phenotype.ssgblup.csv --pedigree cau-data/CAU002/pedigree.csv --bed cau-data/CAU002/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 8 9 --fix 10 10 --random 6 6 --random-effect-names litter --random-covariance-structure litter full --mode AI --trace random --ai-seed 20260725 --threads 16 --gpu --out results/CAU002-ssgblup-gpu
```

## CAU003

AGE/BF

**CPU**

```bash
./bin/ifreml --pheno cau-data/CAU003/phenotype.ssgblup.csv --pedigree cau-data/CAU003/pedigree.csv --bed cau-data/CAU003/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 8 9 --fix 10 10 --random 6 6 --random-effect-names litter --random-covariance-structure litter full --mode AI --trace random --ai-seed 20260725 --threads 16 --out results/CAU003-ssgblup-cpu
```

**GPU**

```bash
./bin/ifreml --pheno cau-data/CAU003/phenotype.ssgblup.csv --pedigree cau-data/CAU003/pedigree.csv --bed cau-data/CAU003/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 8 9 --fix 10 10 --random 6 6 --random-effect-names litter --random-covariance-structure litter full --mode AI --trace random --ai-seed 20260725 --threads 16 --gpu --out results/CAU003-ssgblup-gpu
```

## CAU004

AGE/BF

**CPU**

```bash
./bin/ifreml --pheno cau-data/CAU004/phenotype.ssgblup.csv --pedigree cau-data/CAU004/pedigree.csv --bed cau-data/CAU004/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 11 12 --fix 2,3,6,13 2,3,6,7,13 --cov 8 0 --random 9 9 --random-effect-names litter --random-covariance-structure litter full --mode AI --trace random --ai-seed 20260725 --threads 16 --out results/CAU004-ssgblup-cpu
```

**GPU**

```bash
./bin/ifreml --pheno cau-data/CAU004/phenotype.ssgblup.csv --pedigree cau-data/CAU004/pedigree.csv --bed cau-data/CAU004/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 11 12 --fix 2,3,6,13 2,3,6,7,13 --cov 8 0 --random 9 9 --random-effect-names litter --random-covariance-structure litter full --mode AI --trace random --ai-seed 20260725 --threads 16 --gpu --out results/CAU004-ssgblup-gpu
```

## CAU005

TNB/NBA/LBW

**CPU**

```bash
./bin/ifreml --pheno cau-data/CAU005/phenotype.ssgblup.csv --pedigree cau-data/CAU005/pedigree.csv --bed cau-data/CAU005/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 6 7 8 --fix 2,9 2,9 2,9 --random 1 1 1 --random-effect-names pe --random-covariance-structure pe full --mode AI --trace random --ai-seed 20260725 --threads 16 --out results/CAU005-ssgblup-cpu
```

**GPU**

```bash
./bin/ifreml --pheno cau-data/CAU005/phenotype.ssgblup.csv --pedigree cau-data/CAU005/pedigree.csv --bed cau-data/CAU005/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 6 7 8 --fix 2,9 2,9 2,9 --random 1 1 1 --random-effect-names pe --random-covariance-structure pe full --mode AI --trace random --ai-seed 20260725 --threads 16 --gpu --out results/CAU005-ssgblup-gpu
```

## CAU006

AGE/BF/TNB/NBA/LBW

**CPU**

```bash
./bin/ifreml --pheno cau-data/CAU006/phenotype.ssgblup.csv --pedigree cau-data/CAU006/pedigree.csv --bed cau-data/CAU006/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 13 14 15 16 17 --fix 2,3,6,18 2,3,6,7,18 9,18 9,18 9,18 --cov 8 0 0 0 0 --random 10,0 10,0 0,1 0,1 0,1 --random-effect-names litter pe --random-covariance-structure litter full --random-covariance-structure pe full --cov-structure full --residual-covariance-blocks 1,2 3,4,5 --mode AI --trace random --ai-seed 20260725 --threads 16 --out results/CAU006-ssgblup-cpu
```

**GPU**

```bash
./bin/ifreml --pheno cau-data/CAU006/phenotype.ssgblup.csv --pedigree cau-data/CAU006/pedigree.csv --bed cau-data/CAU006/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 13 14 15 16 17 --fix 2,3,6,18 2,3,6,7,18 9,18 9,18 9,18 --cov 8 0 0 0 0 --random 10,0 10,0 0,1 0,1 0,1 --random-effect-names litter pe --random-covariance-structure litter full --random-covariance-structure pe full --cov-structure full --residual-covariance-blocks 1,2 3,4,5 --mode AI --trace random --ai-seed 20260725 --threads 16 --gpu --out results/CAU006-ssgblup-gpu
```

## CAU007

AGE/BF

**CPU**

```bash
./bin/ifreml --pheno cau-data/CAU007/phenotype.ssgblup.csv --pedigree cau-data/CAU007/pedigree.csv --bed cau-data/CAU007/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 7 8 --fix 9,5 9,5 --mode AI --trace random --ai-seed 20260725 --threads 16 --out results/CAU007-ssgblup-cpu
```

**GPU**

```bash
./bin/ifreml --pheno cau-data/CAU007/phenotype.ssgblup.csv --pedigree cau-data/CAU007/pedigree.csv --bed cau-data/CAU007/genotype --relationship-model ssgblup --ped-gen 0 --g-bending 0 --trait 7 8 --fix 9,5 9,5 --mode AI --trace random --ai-seed 20260725 --threads 16 --gpu --out results/CAU007-ssgblup-gpu
```
