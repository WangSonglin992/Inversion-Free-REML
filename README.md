# IF-REML and IF-MME

[简体中文](README.zh-CN.md) · [CAU benchmark data and commands](benchmarks/cau/README.md)

**IF-REML is an Inversion-Free restricted maximum likelihood method and command-line program for large-scale joint genetic evaluation.** It estimates the genetic, residual, and additional random-effect variance components in animal models. Joint analysis of multiple traits also estimates covariances between traits. Companion software IF-MME uses supplied variance parameters to solve mixed model equations and predict breeding values.

The Inversion-Free approach obtains the required projection operations through mixed model equation solves. It uses stochastic probes for trace estimation or calculates traces from model structure when the selected method and design support that route.

| Program | Version | Use it to |
| --- | --- | --- |
| `ifreml` | IF-REML 1.0.0 | Fit animal models with AI-REML or EM-REML and estimate variance and covariance components. |
| `ifmme` | IF-MME 1.4.3 | Solve mixed model equations with supplied variance parameters and predict estimated breeding values (EBVs). |

## Contents

- [Supported analyses](#supported-analyses)
  - [REML estimation methods](#reml-estimation-methods)
  - [Animal models and record designs](#animal-models-and-record-designs)
- [Supported platforms and downloads](#supported-platforms-and-downloads)
- [Install and run](#install-and-run)
  - [Linux x86-64 and ARM64](#linux-x86-64-and-arm64)
  - [Windows x86-64](#windows-x86-64)
- [Optional GPU installation](#optional-gpu-installation)
  - [Linux x86-64 with NVIDIA CUDA 12](#linux-x86-64-with-nvidia-cuda-12)
  - [Linux x86-64 with Hygon DCU](#linux-x86-64-with-hygon-dcu)
  - [Windows x86-64 with NVIDIA CUDA 12](#windows-x86-64-with-nvidia-cuda-12)
  - [Windows x86-64 with Intel Arc](#windows-x86-64-with-intel-arc)
  - [Windows x86-64 with AMD Radeon 780M](#windows-x86-64-with-amd-radeon-780m)
- [Set up an analysis](#set-up-an-analysis)
  - [Estimate variance components with IF-REML](#estimate-variance-components-with-if-reml)
- [IF-REML option reference](#if-reml-option-reference)
  - [Model, data, and effects](#model-data-and-effects)
  - [Initialization and multi-trait covariance](#initialization-and-multi-trait-covariance)
  - [Execution, output, and resource controls](#execution-output-and-resource-controls)
  - [Trace, precision and probes](#trace-precision-and-probes)
  - [Multi-trait AI-REML stopping controls](#multi-trait-ai-reml-stopping-controls)
  - [Checkpoints and resume](#checkpoints-and-resume)
- [IF-MME CLI and INI reference](#if-mme-cli-and-ini-reference)
  - [Command-line options](#command-line-options)
  - [INI sections and defaults](#ini-sections-and-defaults)
    - [Single-trait card](#single-trait-card)
    - [Multi-trait card](#multi-trait-card)
  - [ADVANCED parameter reference](#advanced-parameter-reference)
    - [Threads and solver](#threads-and-solver)
    - [Preconditioning and optional solver features](#preconditioning-and-optional-solver-features)
    - [Relationship construction and matrix storage](#relationship-construction-and-matrix-storage)
    - [Reliability, spectral, and CUDA options](#reliability-spectral-and-cuda-options)
    - [External relationships and retained legacy fields](#external-relationships-and-retained-legacy-fields)
  - [Optional CUDA and true breeding value comparison](#optional-cuda-and-true-breeding-value-comparison)
  - [Data validation and output](#data-validation-and-output)
- [Example inputs and outputs](#example-inputs-and-outputs)
  - [Output files](#output-files)
  - [Reading the logs](#reading-the-logs)

## Supported analyses

### REML estimation methods

| Method | CLI | Use |
| --- | --- | --- |
| AI-REML | `--mode AI` | The default variance component estimator. Uses the average information matrix to update the variance parameters. |
| EM-REML | `--mode EM` | An expectation–maximization approach to variance component estimation. |
| Joint moments (JM) | `--mode JM` | Produces initial variance estimates for a compatible model. |
| JM-initialized AI-REML | `--mode JMAI` | Uses JM estimates to initialize AI-REML for a compatible model. |

### Animal models and record designs

AI-REML and EM-REML are available for all three animal-model families. The trace and solver routes depend on the analysis design.

| Animal model | Genetic information | Supported REML designs |
| --- | --- | --- |
| ABLUP (A) | Pedigree | Single-trait and multi-trait analyses, including repeatability models |
| GBLUP (G) | Genotypes | Single-trait and multi-trait analyses, including repeatability models |
| ssGBLUP (H) | Pedigree and genotypes in a single-step model | Single-trait and multi-trait analyses, including repeatability models. The model can include both genotyped and non-genotyped individuals. |

- **Single-trait and multi-trait estimation.** Estimate variances for one trait, or fit several traits jointly to estimate their genetic and residual covariances. Multi-trait options include full or diagonal covariance structures and trait-specific model effects.
- **Repeatability and incomplete records.** Fit permanent environment (PE) separately from the genetic effect for individuals with repeated measurements. Supported designs handle unequal numbers of records per individual and allow some traits to be missing on a record. Trait-specific fixed effects, numeric covariates, and additional grouping effects such as litter can be included.
- **Trace computation and execution.** The program selects a compatible stochastic or structural trace route based on the method and model. A structural trace request that is declined can continue with stochastic traces and a warning. The optional GPU path accelerates stochastic probe solves in supported multi-trait AI-REML runs. Supported multi-trait fits can save checkpoints and resume from them.
- **Genetic parameters and prediction.** REML outputs can include variance components, heritability, repeatability, correlations, breeding values and model effect solutions. IF-MME predicts breeding values and model effects using supplied variance parameters or a fitted set of covariance matrices. The example shows how to use REML estimates in an IF-MME prediction card. [Example inputs and outputs](#example-inputs-and-outputs)

## Supported platforms and downloads

The GitHub distribution of IF-REML and IF-MME accepts up to 30,000 genotyped samples per PLINK input. Please contact the development team for larger analyses.

Download the base archive and its dependency file from the repository's **Releases** page. Each base archive contains both programs and supports CPU execution. GPU support requires the relevant driver and optional addon.

| Platform | Base archive | CPU dependencies | Optional GPU execution |
| --- | --- | --- | --- |
| Linux x86-64 | [Linux x86-64](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-linux-x86_64-cp312-glibc217-261210-release.tar.gz) | [glibc 2.17 runtime lock](assets/runtime-glibc217.lock) | NVIDIA CUDA 12 or Hygon DCU |
| Linux ARM64 | [Linux ARM64](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-linux-arm64-cp312-261210-release.tar.gz) | [ARM64 runtime lock](assets/arm64-cp312-runtime.lock) | CPU package |
| Windows x86-64 | [Windows x64](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-windows-x86_64-cp312-261210-release.zip) | [Windows requirements](assets/requirements-windows-x86_64-cp312.txt) | NVIDIA CUDA 12, Intel Arc, or Radeon 780M with a matching OpenCL driver |

Use 64-bit **CPython 3.12** for the platform in the table. On Linux, the x86-64 base targets glibc 2.17 or later, and the ARM64 installation baseline is Ubuntu 20.04 with glibc 2.31. On Windows, use x64 CPython and the x64 Microsoft Visual C++ Redistributable. [Python on Windows](https://docs.python.org/3.12/using/windows.html) · [Microsoft Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)

Check the downloaded archive against its entry in the [SHA-256 manifest](assets/SHA256SUMS). Use `sha256sum <filename>` on Linux or `Get-FileHash -Algorithm SHA256 -LiteralPath <filename>` in PowerShell.

## Install and run

### Linux x86-64 and ARM64

Choose the archive and dependency lock for `uname -m`. Linux also needs the shared library `libpython3.12.so.1.0` and compatible C++ and OpenMP runtimes. Select an existing CPython 3.12 installation with shared-library support, or use a user-owned Python build on systems where the distribution provides an older version. [Python on Unix](https://docs.python.org/3.12/using/unix.html)

From the download directory, set these two variables for your platform.

```bash
# Linux x86-64
archive=ifreml-linux-x86_64-cp312-glibc217-261210-release.tar.gz
lock=runtime-glibc217.lock

# For Linux ARM64, use these values instead.
# archive=ifreml-linux-arm64-cp312-261210-release.tar.gz
# lock=arm64-cp312-runtime.lock
```

```bash
mkdir -p ifreml
tar -xzf "$archive" -C ifreml
cp "$lock" ifreml/
cd ifreml

python3.12 -m venv .venv
py="$PWD/.venv/bin/python"
"$py" -m pip install --only-binary=:all: --require-hashes -r "$lock"
```

For the CPU workflow, continue below. For GPU execution, install the [optional GPU dependencies](#optional-gpu-installation) in the same environment first. Configure the launcher from the extracted directory.

```bash
py="$PWD/.venv/bin/python"
base=$("$py" -c 'import sys; print(sys.base_prefix)')
site=$("$py" -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
lib=$("$py" -c 'import sysconfig; print(sysconfig.get_config_var("LIBDIR") or "")')
test -f "$lib/libpython3.12.so.1.0" || lib="$base/lib"

export PYTHONHOME="$base"
export PYTHONPATH="$site"
export LD_LIBRARY_PATH="$lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

./bin/ifreml --help
./bin/ifmme --help
```

### Windows x86-64

Run these commands in PowerShell from the download directory.

```powershell
Expand-Archive -LiteralPath .\ifreml-windows-x86_64-cp312-261210-release.zip -DestinationPath .\ifreml
Copy-Item -LiteralPath .\requirements-windows-x86_64-cp312.txt -Destination .\ifreml
Set-Location .\ifreml

py -3.12 -m venv .venv
$python = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $python -m pip install --only-binary=:all: -r .\requirements-windows-x86_64-cp312.txt
```

Install any [optional GPU dependencies](#optional-gpu-installation) before configuring the launcher. Run the following in PowerShell from the extracted directory. The DLL search paths also cover NVIDIA runtime wheels when they are installed.

```powershell
$python = (Resolve-Path .\.venv\Scripts\python.exe).Path
$base = & $python -c 'import sys; print(sys.base_prefix)'
$site = & $python -c "import sysconfig; print(sysconfig.get_path('purelib'))"
$nvidia = Join-Path $site 'nvidia'
$dllDirs = @()
if (Test-Path -LiteralPath $nvidia) {
    $dllDirs = @(Get-ChildItem -LiteralPath $nvidia -Recurse -File -Filter *.dll |
        Select-Object -ExpandProperty DirectoryName -Unique)
}
$env:PYTHONHOME = $base
$env:PYTHONPATH = $site
$env:Path = (@($base) + $dllDirs + @($env:Path)) -join ';'

.\bin\ifreml.exe --help
.\bin\ifmme.exe --help
```

These settings apply to the current terminal. When switching to a different Python environment, open a fresh terminal and configure the launcher for that environment.

## Optional GPU installation

The `ifreml --gpu` option accelerates probe solves in supported multi-trait AI-REML analyses using stochastic traces. It looks for NVIDIA CUDA, Hygon DCU, then a supported integrated GPU. The GPU probe solver uses spectral preconditioning by default. If acceleration is unavailable, the program reports the reason and continues on the CPU. GPU dependencies are installed separately from the base package.

### Linux x86-64 with NVIDIA CUDA 12

Install a compatible NVIDIA driver, CUDA 12 runtime, and NVRTC. Extract the [Linux CUDA addon](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-cuda12-linux-x86_64-cp312-261210.zip) and install its locked dependencies in the base environment. [NVIDIA CUDA compatibility](https://docs.nvidia.com/deploy/cuda-compatibility/minor-version-compatibility.html)

```bash
./.venv/bin/python -m pip install --require-hashes --no-deps --only-binary=:all: \
  -r /path/to/cuda-addon/requirements-cuda12-cp312.lock
```

### Linux x86-64 with Hygon DCU

Use the Hygon driver and the site's DTK 26.04 / HIP 6.3.26113 runtime. Load the site-provided DTK environment and install the wheels from the [Hygon DCU addon](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-dcu-dtk26.04-linux-x86_64-cp312-261210.zip) after the CPU dependencies. Use separate environments for the NVIDIA and Hygon CuPy variants.

```bash
./.venv/bin/python -m pip install --no-index --no-deps /path/to/dcu-addon/wheels/*.whl
```

### Windows x86-64 with NVIDIA CUDA 12

Install a compatible NVIDIA driver. Extract the Windows CUDA addon to `cuda-addon/` within the base directory, then install its CUDA 12 Python runtime dependencies in the base environment. [Windows CUDA addon](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-cuda12-windows-x86_64-cp312-261210.zip)

```powershell
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r .\cuda-addon\requirements-windows-cuda12-cp312.txt
```

### Windows x86-64 with Intel Arc

The Intel Arc integrated GPU support list below applies to the specified Core Ultra H-series processors. Each generation lists one Windows driver version used on its representative test system.

| Processor generation | Supported processors | Integrated graphics | Driver used on the representative system |
| --- | --- | --- | --- |
| Intel Core Ultra Series 1 (100 series, Meteor Lake) | Intel Core Ultra 5 125H, Intel Core Ultra 7 155H, Intel Core Ultra 9 185H | Intel Arc Graphics | `32.0.101.9175` (Core Ultra 5 125H) |
| Intel Core Ultra Series 2 (200H series, Arrow Lake-H) | Intel Core Ultra 5 225H, Intel Core Ultra 7 255H, Intel Core Ultra 9 285H | Intel Arc 130T on the 225H, Intel Arc 140T on the 255H and 285H | `32.0.101.6554` (Core Ultra 5 225H, Arc 130T) |
| Intel Core Ultra Series 3 (300 series, Panther Lake) | Intel Core Ultra 5 338H, Intel Core Ultra X7 358H, Intel Core Ultra X9 388H | Intel Arc B370 on the 338H, Intel Arc B390 on the 358H and 388H | `32.0.101.8991` (Core Ultra 5 338H, Arc B370) |

For Series 3, the tested Arc B370 configuration has 10 Xe cores. Arc B390 has 12 Xe cores and is included in the support list based on the shared Xe3 graphics architecture. Model-by-model testing of other Core Ultra processors, including lower-power non-H models, is incomplete. The compatibility guarantee covers the listed models. [Intel Series 1 specifications](https://www.intel.com/content/www/us/en/ark/products/codename/90353/products-formerly-meteor-lake.html) · [Intel Series 2 specifications](https://www.intel.com/content/www/us/en/products/details/processors/core-ultra/series-2/products.html) · [Intel Series 3 specifications](https://www.intel.com/content/www/us/en/ark/products/codename/237132/products-formerly-panther-lake.html) · [Intel Xe architecture reference](https://dgpu-docs.intel.com/overview/support-matrix/omix-support-matrix.html)

Install a compatible Intel graphics driver with OpenCL support. Put the Intel Arc addon ZIP in the Windows base directory and extract it there so its `lib/` tree joins the existing one. Install the addon requirements into the same Python environment. [Intel Arc addon](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-intel-xpu-windows-x86_64-261210-validation.zip) · [Intel Arc drivers](https://www.intel.com/content/www/us/en/download/785597/intel-graphics-software.html)

```powershell
Expand-Archive -LiteralPath .\ifreml-intel-xpu-windows-x86_64-261210-validation.zip -DestinationPath .
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r .\requirements-intel-xpu.txt
```

### Windows x86-64 with AMD Radeon 780M

AMD integrated GPU support covers Radeon 780M. The representative system was an AMD Ryzen 7 8745HS from the Ryzen 8000 Series (Hawk Point), with Windows display driver `32.0.32029.2010`. Other AMD integrated graphics platforms remain unverified, including the AMD Ryzen AI Max+ 395 with Radeon 8060S graphics. [AMD Ryzen 7 8745HS specifications](https://www.amd.com/en/products/processors/laptop/ryzen/8000-series/amd-ryzen-7-8745hs.html) · [AMD Ryzen AI Max+ 395 specifications](https://www.amd.com/en/support/downloads/drivers.html/processors/ryzen/ryzen-ai-max-series/amd-ryzen-ai-max-plus-395.html)

Use this addon with a Radeon 780M device reported by OpenCL as `gfx1103`, driver `3686.0 (PAL,LC)`, and OpenCL C 2.0. The bundled manifest lists the complete device identity, which IF-REML checks before loading the binary. A different device or driver identity requires a matching addon. [Radeon 780M addon](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-radeon-780m-windows-x86_64-opencl3686-261211.zip)

Place the addon ZIP in the extracted Windows base directory and run these commands before configuring the executable's Python environment.

```powershell
Expand-Archive -LiteralPath .\ifreml-radeon-780m-windows-x86_64-opencl3686-261211.zip -DestinationPath .
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r .\requirements-amd-radeon.txt
```

Finish the Windows launcher setup, then add `--gpu` to a supported multi-trait stochastic AI-REML command.

## Set up an analysis

IF-REML takes a phenotype file with a header and an individual ID in column 1. Column numbers start at **1**. A pedigree file uses header columns `ID`, `Sire`, `Dam` in that order. PLINK binary input uses the shared prefix of the `.bed`, `.bim`, and `.fam` files. Use consistent individual IDs across the inputs. For repeated measurements, keep one phenotype row per record.

| Relationship data provided | Model selected in automatic mode |
| --- | --- |
| Pedigree | ABLUP |
| PLINK binary genotype files | GBLUP |
| Pedigree and PLINK binary genotype files | ssGBLUP |

### Estimate variance components with IF-REML

Suppose `phenotype.tsv` has columns `ID, Herd, Age, Yield, Fat, Litter`. The examples show single-trait AI-REML, two-trait AI-REML with repeatability, and two-trait EM-REML with repeatability. On Windows, use `.\bin\ifreml.exe` with the same options.

```bash
./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv \
  --trait 4 --fix 2 --cov 3 --out results/yield

./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv --bed genotypes \
  --trait 4 5 --fix 2 --cov 3 --random 1 --out results/two_traits

./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv \
  --mode EM --trait 4 5 --fix 2 --cov 3 --random 1 --out results/two_traits_em
```

For GBLUP, use `--bed genotypes` as the relationship input. `--random 1` adds an individual-level permanent environment effect for repeated records. Add `--gpu` to the second command to request compatible stochastic GPU probe solves.

## IF-REML option reference

The tables below cover the options displayed by the release's `ifreml --help`.

### Model, data, and effects

IF-REML column numbers start at 1. The headered phenotype file has individual ID in column 1. Pedigree data has individual, sire, and dam columns. PLINK input uses matching `PREFIX.bed`, `PREFIX.bim`, and `PREFIX.fam` files. Relative paths use the current working directory.

| Option | Aliases | Effect and requirement | Default or scope |
| --- | --- | --- | --- |
| `-p FILE` | `--pheno FILE` | Phenotype input. | Required. Include a header and ID in column 1. |
| `-t COL ...` | `--trait`, `--pheno-pos` | Enter one column for a single-trait analysis or two or more for a multi-trait analysis. The order sets trait order in matrices and results. | Column 9 if omitted. |
| `-b PREFIX` | `--bed`, `--geno` | PLINK bed/bim/fam prefix. | Required for GBLUP and ssGBLUP. |
| `--pedigree FILE` | — | Pedigree with individual, sire, and dam columns. | Required for ABLUP and ssGBLUP. |
| `--relationship-model MODEL` | — | `auto`, `ablup`, `gblup`, or `ssgblup`. Auto selects ABLUP from pedigree alone, GBLUP from PLINK alone, ssGBLUP from both. | `auto`. Requesting GBLUP while supplying pedigree resolves to ssGBLUP. |
| `--g-bending VALUE` | — | Override the diagonal adjustment to explicit G. Use a finite, nonnegative number. It applies during G construction for GBLUP and after scaling and blending for ssGBLUP. | Omit for the model's default. |
| `-f COLS ...` | `--fix`, `--fixed` | Fixed-effect columns. Commas separate columns within one trait, and spaces separate traits. A single group is shared across all traits. `0` means none. | No additional fixed effect. |
| `-c COLS ...` | `--cov`, `--covar` | Covariate columns, using the same trait-group syntax. | None. |
| `-r COLS ...` | `--random` | Additional random-effect group columns, such as permanent environment or litter. Each position is a block. `0` means no effect in that position. | None. |
| `-m MODE` | `--mode` | `AI` (AI-REML), `EM` (EM-REML), `JM` (variance initialization), or `JMAI` (JM initialization followed by AI-REML). For single-trait JM initialization, use the individual ID column if fitting PE. | `AI` when omitted or empty. JM returns initial values only. |

In a file with individual ID in column 1, herd in 2, age in 3, season in 4 and traits in columns 9 and 10, this command assigns herd and season to the first trait, herd to the second trait, and age and individual PE to both.

~~~bash
./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv --bed genotypes \
  --trait 9 10 --fix 2,4 2 --cov 3 --random 1
~~~

If litter ID is in column 7, `--trait 9 10 11 --random 1,7 1,7 1,0 --random-effect-names PE Litter` applies individual PE to all three traits and litter only to the first two. The names and zero placeholder keep the random-effect block order aligned across traits.

### Initialization and multi-trait covariance

| Option | Effect | Default or scope |
| --- | --- | --- |
| `--h2 VALUE` | Initial heritability for automatic variance initialization. For example, `--h2 0.25` starts from 0.25. | `0.30`. JM, explicit matrices, and checkpoints can supply the initial state instead. |
| `--random-ratios VALUE ...` | Initial additional-random-effect variance / residual-variance ratios, ordered like `--random`. | Single-trait initialization only. |
| `--record-policy POLICY` | For eligible unmapped records in multi-trait GBLUP, select `drop_unmapped` or `keep_fixed_residual`. The latter keeps eligible records in the fixed-effect and residual parts. | `drop_unmapped`. |
| `--g0 ROW ...` | Initial animal covariance. Each token is one row with comma-separated values. | Multi-trait. If specified, also supply `--r0`. Omit both for automatic initialization. |
| `--r0 ROW ...` | Initial residual covariance, one row per token. | Multi-trait. Supply together with `--g0`. |
| `--cov-structure TYPE` | Animal and residual covariance structure, `full` or `diagonal`. This does not set additional random-effect structure. | `full`. |
| `--residual-covariance-blocks GROUP ...` | Partition residual covariance by 1-based positions in `--trait` order. List every trait position exactly once. Estimate covariance within each group and fix it at zero between groups. | Multi-trait, requires `--cov-structure full`. Example for five traits: `--residual-covariance-blocks 1,2 3,4,5`. |
| `--random-effect-names NAME ...` | Name additional random-effect blocks in `--random` order. | ID column defaults to `PE`. Other columns use header names. |
| `--random-covariance NAME ROW ...` | Initial covariance for a named additional block, one matrix row per token. Repeat once per block. | Omit all for automatic initialization. Manual initialization supplies G0, R0, and every named random block. A nonzero off-diagonal value requires that block to be `full`. |
| `--random-covariance-structure NAME TYPE` | Set one additional block to `diagonal` or `full`. | `diagonal`. Use `full` to estimate its trait covariances. |

This three-trait example groups traits 1 and 2 in one residual block, and trait 3 in a second. Animal and PE covariance are full.

~~~bash
./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv --bed genotypes \
  --trait 9 10 11 --fix 4,5 4 0 --cov 6 --random 1 --random-effect-names PE \
  --cov-structure full --residual-covariance-blocks 1,2 3 \
  --g0 0.90,0.20,0.10 0.20,0.70,0.08 0.10,0.08,0.50 \
  --r0 1.20,0.12,0.00 0.12,1.00,0.00 0.00,0.00,0.80 \
  --random-covariance PE 0.30,0.05,0.02 0.05,0.25,0.01 0.02,0.01,0.20 \
  --random-covariance-structure PE full --out results/three-trait
~~~

For automatic initialization, omit `--g0`, `--r0` and all `--random-covariance` entries. A `0` effect group omits that effect for the associated trait. Covariance starting values and the chosen structure determine the parameters being estimated.

### Execution, output, and resource controls

| Option | Effect | Default or scope |
| --- | --- | --- |
| `--out PREFIX`, `-o` | Set the output prefix, optionally with a path, such as `--out results/run1`. | `outputs` when omitted. An existing directory or trailing path separator uses directory semantics. |
| `--threads N`, `-n` | Set a hard CPU thread cap, for example `--threads 8`. | If omitted, uses Slurm allocation and CPU affinity, up to 16. |
| `--gpu` | Request GPU probe solves for supported multi-trait stochastic AI-REML. Backend preference is CUDA, HIP/DCU, then supported integrated GPU. | Optional. Warns and continues on CPU if unavailable. |
| `--jm-checkpoint-variant VARIANT` | Select `fixed1024_v0_2` or `checkpoint_early_stop_v1` for JM/JMAI initialization. | `fixed1024_v0_2`. The value is part of the checkpoint strategy identity. |
| `--ped-gen N` | ssGBLUP pedigree backtracking depth. | `3`. `0` uses the complete target-ancestor closure. |
| `--if-evd-mem-gib GIB` | Memory budget for solving and structural-trace work. | Omit for automatic resource-based selection. |
| `--ai-structural-work-limit-flops FLOPS` | Work limit for measured structural-trace phases. | Omit for route default. Supplied value must be a positive integer. |
| `-h`, `--help` | Print the full help for all visible IF-REML CLI options and exit. | No analysis is run. |

~~~bash
./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv --bed genotypes \
  --trait 9 10 11 --fix 4 --cov 6 --random 1 --out results/three-trait
~~~

For a single-trait run with one additional random effect, `--h2 0.30 --random 1 --random-ratios 0.25` supplies initial genetic and PE settings. An ssGBLUP analysis can set `--ped-gen 0 --threads 8 --if-evd-mem-gib 16` for complete ancestry, an eight-thread cap and a 16 GiB budget. Set a structural-trace work limit with a positive integer, for example `--ai-structural-work-limit-flops 1000000000000`.

### Trace, precision and probes

| Option | Default and scope | Description |
| --- | --- | --- |
| `--trace {random,structural}` | Automatically selected when omitted | AI and JMAI default to random traces. When omitted for EM, single-trait ABLUP and GBLUP use their existing default policies, and single-trait ssGBLUP and multi-trait EM use random traces. A structural trace requires a supported model and sufficient resources. IF-REML warns and retries with random traces if structural admission is declined before fitting. |
| `--ai-probes N` | Multi-trait random traces: `20` | Number of probes in the initial stochastic trace batch. Applies to multi-trait random traces. |
| `--ai-max-probes N` | Multi-trait AI random traces: `80` | Maximum probe count available to adaptive trace refinement. The fitter may stop before reaching the ceiling. |
| `--ai-probe-batch N` | `20` | Number of new probes requested per adaptive expansion of a multi-trait AI trace. |
| `--ai-seed N` | `20260725` | Seed used to generate multi-trait stochastic probes. Reuse it when you want the same initial random-probe stream. |
| `--ai-solve-rel-res-tol X` | `1e-7` | Maximum relative residual for linear solves inside single-trait and multi-trait REML. The outer variance-component fit uses `--ai-tol`. |
| `--ai-objective-lanczos-steps N` | Single trait: `16`. Multi-trait: `32`. | Maximum Lanczos depth for the stochastic SLQ objective approximation. Standard errors and uncertainty bounds are reported separately. |

For a multi-trait AI fit, `--trace random --ai-probes 32 --ai-max-probes 128 --ai-probe-batch 32 --ai-seed 17` starts with 32 probes and allows up to 128 in batches of 32. For a run that evaluates an SLQ objective, `--ai-objective-lanczos-steps 48 --ai-solve-rel-res-tol 1e-8` sets the Lanczos limit to 48 and the inner relative residual limit to `1e-8`.

### Multi-trait AI-REML stopping controls

These controls adjust the outer variance-component fit. The inner linear-solve residual setting remains `--ai-solve-rel-res-tol`.

| Option | Default and scope | Description |
| --- | --- | --- |
| `--ai-maxit N` | Single-trait AI: `20`. Single-trait EM: `180`. Multi-trait: `50`. | Outer fitting limit. The new EM routes count evaluated covariance states, including the returned state, and cap the limit at 200. JMAI applies the limit to its AI-REML fit. |
| `--ai-tol X` | Ordinary single-trait fits: `5e-3`. Multi-trait fits: `1e-5`. | Outer fit tolerance. For EM-REML, it overrides the default EM-specific stopping tolerance. EM defaults to `5e-3` for a single trait and `1e-5` for multiple traits. Multi-trait AI criteria are described below. |
| `--ai-objective-change-stop {on,off}` | Multi-trait AI-REML: `on` | On eligible exact routes, allows the objective-change clause to contribute to strict convergence when objective or score movement and the certified predicted improvement satisfy `--ai-tol`. Applies to multi-trait AI-REML. Setting `off` restores strict score-based convergence. |
| `--ai-parameter-stationary-stop {on,off}` | Multi-trait AI-REML: `on` | On stochastic-trace routes, stops when every component's relative parameter change remains within the configured band for the required accepted updates, or when the round cap is reached. The log records this parameter-stability stop, with `converged=false`. Applies to multi-trait AI-REML. |
| `--ai-parameter-stationary-band X` | `1e-3` | Maximum relative change allowed for every variance or covariance component in one accepted update before the multi-trait parameter-stationarity counter advances. |
| `--ai-parameter-stationary-patience N` | `10` | Number of consecutive accepted updates required to trigger the multi-trait parameter-stationarity stop. |
| `--ai-parameter-stationary-round-cap N` | `60` | Multi-trait parameter-stationarity safeguard. It can stop the run at this many outer rounds when the value is smaller than `--ai-maxit`. |
| `--ai-parameter-stationary-abs-floor-ratio X` | `1e-6` | Scale-aware absolute floor used when assessing relative change in components near zero. |
| `--ai-gradient-snr-stop {on,off}` | Multi-trait AI-REML: `on` | On stochastic routes, checks each free parameter direction using `abs(score_i) / SE_i`. If every direction is below the configured threshold, the update is declined. The fit can request additional probes. Reaching the required number of consecutive decisions or exhausting the probe budget at the noise floor records general convergence. |
| `--ai-gradient-snr-ratio R` | `2.0` | Signal-to-noise threshold for the directional gradient gate. |
| `--ai-gradient-snr-patience N` | `10` | Consecutive noise-floor decisions required before stopping when probe budget remains. |

To use a lower outer iteration ceiling while retaining defaults for the other fit controls, add `--ai-maxit 30`. For a deliberate multi-trait AI sensitivity run, `--ai-gradient-snr-stop off --ai-maxit 80` disables the stochastic gradient noise-floor gate and raises the iteration ceiling. Record the settings with the results because they change when the outer fit can stop.

For a fit with an outer limit of 80, `--ai-maxit 80 --ai-parameter-stationary-band 0.002 --ai-parameter-stationary-round-cap 40` sets the relative band to `0.002` and the parameter-stationarity round cap to 40. An earlier stop may still occur.

### Checkpoints and resume

| Option | Scope | Description |
| --- | --- | --- |
| `--checkpoint FILE` | Supported multi-trait fits | Writes checkpoint state after each accepted parameter update. |
| `--resume` | Requires `--checkpoint` | Resumes the supported fit from the checkpoint file. |

Keep the inputs, trait order, relationship data, initial covariances, mode and checkpointed fit controls consistent when resuming. The following example uses the accompanying two-trait data from the `examples/` directory next to `bin/`. It creates an EM checkpoint at two evaluated states, then raises the limit to three. The resume command uses a new output prefix to retain the partial run's files.

```bash
mkdir -p results
../bin/ifreml -p inputs/phenotype.tsv --pedigree inputs/pedigree.tsv -t 3 4 \
  -f 2 -r 1 --mode EM --trace random --ai-maxit 2 \
  --checkpoint results/em-state.json --out results/em-part
../bin/ifreml -p inputs/phenotype.tsv --pedigree inputs/pedigree.tsv -t 3 4 \
  -f 2 -r 1 --mode EM --trace random --ai-maxit 3 \
  --checkpoint results/em-state.json --resume --out results/em-resumed
```

## IF-MME CLI and INI reference

IF-MME predicts breeding values by solving mixed model equations with supplied variance parameters. It supports single-trait and multi-trait ABLUP, GBLUP and ssGBLUP.

### Command-line options

Use `./bin/ifmme` on Linux or `.\bin\ifmme.exe` in Windows PowerShell.

| Option | Required for prediction | Description |
| --- | --- | --- |
| `--ini INI` | Yes | Read an INI prediction card. |
| `--out PREFIX` | No | Set a path and filename prefix for predictions or a standalone utility. `results/run1` writes files such as `results/run1_ebv_solutions_ABLUP_multi.csv`. Existing prefix outputs are protected. |
| `--output DIR` | No | Set an output directory. `--out` takes precedence if both are given. |
| `--inbreeding PED_FILE` | Utility | Calculate pedigree inbreeding coefficients and exit. A pedigree file is required. |
| `--makeG` | Utility | Build and export G from PLINK binary input and exit. Requires `--bfile`. |
| `--bfile PREFIX` | With `--makeG` | PLINK prefix without the `.bed`, `.bim`, or `.fam` extension. |
| `--help`, `-h` | No | Print help and exit. |
| `--version`, `-v` | No | Print the packaged version and exit. |
| `--about` | No | Print program information and exit. |

Run one operation per command. Normal prediction uses `--ini`. `--makeG` and `--inbreeding` are separate utilities. Relative paths are resolved from the current working directory. An output path naming an existing directory, or ending with a directory separator, selects directory output. A filename prefix produces names of the form `PREFIX_<result>.csv` and a `<prefix>_diagnostics/` directory. Without `--out` or `--output`, IF-MME uses `GENERAL.output_dir`. If that is empty, it creates a timestamped directory beside the INI.

~~~bash
./bin/ifmme --ini prediction.ini --out results/run1
./bin/ifmme --inbreeding inputs/pedigree.tsv --out results/pedigree
./bin/ifmme --makeG --bfile inputs/genotypes --out results/G_matrix.csv
~~~

### INI sections and defaults

The card is UTF-8. Column indices start at 1 and include the ID column.

| Section | Required values | Optional values and defaults |
| --- | --- | --- |
| `[GENERAL]` | — | `mode=single`, `relation_model=auto`, `output_dir=` (empty). |
| `[PATHS]` | `phenotype_file` | `pedigree_file=`, `bed_file_basename=`. The BED value is a prefix shared by `.bed/.bim/.fam`. |
| `[COLUMNS]` | — | `pheno_col_id=1`, `ped_col_id=1`, `ped_col_sire=2`, `ped_col_dam=3`. |
| `[MODEL_PARAMS_SINGLE]` | `trait_col` in single mode | `h2=0.5`, `fixed_effects=`, `covariates=`, `random_effects=`, `random_ratios=`. |
| `[MODEL_PARAMS_MULTI]` | `G0` and `R0` for multi-trait prediction | `random_effect_names=`, `random_covariances=`, `record_policy=drop_unmapped`. |
| One `[Tn]` or `[Trait_name]` section per trait | `trait_col` for each trait | `fixed_effects`, `covariates`, `random_effects`, `random_ratios`. |
| `[ADVANCED]` | — | Solver, relationship-building, storage, GPU and diagnostic controls. Normal prediction can omit this section. |
| `[TEST]` | — | Optional `tbv_col_single` and `tbv_col_multi` columns for true breeding value checks. |

With `relation_model=auto`, pedigree alone selects ABLUP, PLINK alone selects GBLUP, and pedigree plus PLINK selects ssGBLUP. IDs must match across phenotype, pedigree and genotype inputs.

#### Single-trait card

Give the response column in `trait_col`. Use the known heritability `h2` strictly between 0 and 1. In prediction, `random_ratios` supplies the known variance-to-residual ratio for each active additional random effect in column order. For example, `0.25` gives the effect one quarter of the residual variance. Save this card as `prediction-single.ini` in the supplied `examples/` directory. Its phenotype columns are `ID, Herd, t1, t2`. The animal ID also groups repeated records for the PE effect.

~~~ini
[GENERAL]
mode = single
relation_model = auto

[PATHS]
phenotype_file = inputs/phenotype.tsv
pedigree_file = inputs/pedigree.tsv

[COLUMNS]
pheno_col_id = 1
ped_col_id = 1
ped_col_sire = 2
ped_col_dam = 3

[MODEL_PARAMS_SINGLE]
trait_col = 3
fixed_effects = 2
h2 = 0.35
random_effects = 1
random_ratios = 0.25
~~~

#### Multi-trait card

Write a section for each trait. The order in the file, rather than the trait's phenotype column number, sets the row and column order of all covariance matrices. A `[Trait_Yield]` section can also be used to label a trait as Yield. Put categorical fixed effects in `fixed_effects`, numerical covariates in `covariates`, and the extra random-effect columns in `random_effects`. Use commas within each list and `0` in a trait's random-effect position to omit that block on that trait.

`G0` is the animal genetic covariance and `R0` is the residual covariance. Both must be symmetric positive definite and square with one row per trait. With additional effects, `random_effect_names` sets the block order, and `random_covariances` maps each block name to its complete covariance matrix. An optional per-trait `random_ratios` list follows the active extra effects in that section. The supplied card uses a two-trait PE covariance block. [Download prediction.ini](examples/prediction.ini)

~~~ini
[GENERAL]
mode = multi
relation_model = auto

[PATHS]
phenotype_file = inputs/phenotype.tsv
pedigree_file = inputs/pedigree.tsv

[COLUMNS]
pheno_col_id = 1
ped_col_id = 1
ped_col_sire = 2
ped_col_dam = 3

[MODEL_PARAMS_MULTI]
G0 = [[1.2803362854, 0.075453213], [0.075453213, 0.2773101406]]
R0 = [[0.6743465975, 0.1052032789], [0.1052032789, 0.7420514449]]
random_effect_names = PE
random_covariances = {"PE": [[0.0603881931, 0.0], [0.0, 0.0621832371]]}

[t1]
trait_col = 3
fixed_effects = 2
random_effects = 1

[t2]
trait_col = 4
fixed_effects = 2
random_effects = 1

[ADVANCED]
num_threads = 1
~~~

The above card fits pedigree-only ABLUP. For ssGBLUP add `bed_file_basename = inputs/genotypes` in `[PATHS]` and keep the pedigree. For GBLUP use the BED prefix as the relationship input. Both genomic configurations keep the trait sections and known covariances.

Run the two cards from `examples/`, which sits next to the installed `bin/` directory.

~~~bash
cd examples
../bin/ifmme --ini prediction-single.ini --out results/mme/single
../bin/ifmme --ini prediction.ini --out results/mme/multi
~~~

~~~powershell
Set-Location .\examples
..\bin\ifmme.exe --ini prediction-single.ini --out results\mme\single
..\bin\ifmme.exe --ini prediction.ini --out results\mme\multi
~~~

### ADVANCED parameter reference

`[ADVANCED]` can be omitted. Values below are the card-loader defaults. A setting applies only when its model and solve route support it.

#### Threads and solver

| Key | Default | Description |
| --- | --- | --- |
| `num_threads` | Automatic, capped at 16 | CPU thread cap based on Slurm allocation and CPU affinity. An explicit number sets the cap. |
| `solver_thread_policy` | `auto` | `auto` calibrates a team within the cap, `fixed` uses the cap without calibration. |
| `solver_thread_tuning_budget_sec` | `1.0` | CPU-team calibration budget in seconds. Must be positive. |
| `solver_strategy` | `auto` | Chooses supported pedigree or explicit-genomic routes. Genomic `implicit` is rejected. |
| `max_solver_iterations` | `15000` | PCG iteration budget shared across stages. |
| `final_rtol`, `final_atol` | `1e-6`, `1e-6` | Final relative and absolute residual tolerances. |

#### Preconditioning and optional solver features

| Key | Default | Description |
| --- | --- | --- |
| `preconditioner_mode` | `jacobi` | Main iterative MME preconditioner. |
| `apy_core_size` | `0` | APY core size. Zero is automatic. |
| `preconditioner_memory_budget_gb` | `0` | Preconditioner memory budget. Zero is automatic. |
| `preconditioner_memory_budget_ratio` | `0.25` | Available-memory fraction used for the preconditioner budget. |
| `preconditioner_min_core_size` | `1` | Minimum APY core size. |
| `preconditioner_omega_gen`, `preconditioner_omega_nongen` | `0.9`, `1.0` | Preconditioner weights for genotyped and non-genotyped blocks. |
| `force_simple_diag_preconditioner` | `false` | Request simple diagonal preconditioning where supported. |
| `enable_augmentation` | `auto` | Select eligible augmentation automatically. Also accepts `true` and `false`. |
| `augmentation_basis_mode` | `ssgblup_blocks` | Basis construction for augmentation. |
| `augmentation_max_vectors`, `augmentation_stage_limit` | `2`, `2` | Augmentation vector and stage limits. |
| `enable_deflation`, `enable_schur_elim`, `enable_r_prewhiten` | `false` | Request supported deflation, Schur elimination, or residual prewhitening. |
| `approximate_preconditioner` | `false` | Permit supported approximate-preconditioner routes. |
| `multi_trait_coupled_precond` | `false` | Request a supported coupled multi-trait preconditioner. |
| `multi_trait_coupling_rank` | `0` | Coupled preconditioner rank. |
| `multi_trait_coupling_source`, `multi_trait_coupling_scale` | `g0_inv`, `weighted` | Coupling information source and scaling policy. |
| `precond_size_threshold` | `20000` | Size threshold for automatic preconditioner selection. |
| `stage2_plateau_window`, `stage2_plateau_tol`, `stage2_plateau_check_interval` | `200`, `1e-4`, `10` | Stage 2 plateau window, tolerance, and check interval. |

#### Relationship construction and matrix storage

| Key | Default | Description |
| --- | --- | --- |
| `g_load_strategy` | `auto` | G loading policy: `auto`, `in_memory`, or `memmap`. |
| `g_mem_threshold_ratio` | `0.5` | Memory ratio for automatic G loading. |
| `block_size_G` | `110000` | Marker block size used to construct G. |
| `enable_matrix_storage` | `auto` | Automatic storage selection. Also accepts `true` or `false`. |
| `matrix_storage_dtype` | `auto` | Stored G precision: `auto`, `float64`, or `int2`. |
| `g_memmap_filename`, `overwrite_g_memmap` | `G_matrix_memmap_temp.dat`, `true` | Memmap filename and overwrite permission. |
| `existing_G_matrix_path` | Empty | Load a supplied explicit G matrix. |
| `bed_count_A1`, `standardize_covariates` | `false` | Select PLINK A1 dosage counting and covariate standardization. |
| `g_bending_build`, `apply_g_bending_build` | `0.0`, `false` | G build-stage bending value and enable switch. |
| `g_blending_alpha` | `0.05` | Genomic relationship blending weight. |
| `g_bending_ssgblup` | `0.0` | Bending amount after single-step integration. |
| `explicit_A22` | `auto` | Select A22 representation automatically. |
| `missing_rate_threshold_geno`, `missing_rate_threshold_pheno` | `0.1`, `0.5` | Genotype and phenotype missing-rate thresholds. The phenotype threshold is between 0 and 1. |
| `max_genotyped_individuals` | `30000` | Genotype-count limit for supported data routes. |

#### Reliability, spectral, and CUDA options

| Key | Default | Description |
| --- | --- | --- |
| `calc_reliability` | `false` | Request reliability output where supported. |
| `hutchinson_probes` | `32` | Probe count for supported reliability traces. |
| `cg_rtol_hutch`, `cg_maxiter_hutch` | `1e-5`, `2000` | Reliability solve tolerance and iteration limit. |
| `write_inbreeding_file` | `false` | Write inbreeding coefficients when available. |
| `ssif_spectral_pcg` | `off` | Single-trait ssGBLUP spectral-PCG policy: `off`, `auto`, or `on`. |
| `ssif_spectral_pedigree_probes` | `12` | Probe count used for spectral pedigree work. |
| `ssif_spectral_min_expected_rhs` | `8` | Minimum expected right-hand-side count for automatic admission. |
| `ssif_spectral_min_speedup` | `1.30` | Minimum predicted speedup for automatic admission. |
| `ssif_eta_operator` | `off` | Single-trait ssGBLUP eta operator: `off` or `on`. |
| `ssif_deflation_rank` | `0` | Single-trait ssGBLUP deflation rank. Zero requests none. |
| `use_cuda` | `false` | Explicitly request a compatible IF-MME CUDA route. CUDA is not automatically selected. |
| `cuda_devices` | Empty | Optional CUDA device list. |
| `cuda_dtype`, `cuda_use_nccl` | `float64`, `true` | CUDA arithmetic type and multi-GPU collective policy. |

#### External relationships and retained legacy fields

| Key | Default | Description |
| --- | --- | --- |
| `use_external_H_inv` | `false` | Use an external H inverse on supported routes. |
| `external_H_inv_path`, `external_H_inv_format` | Empty, `npy` | Path and format for an external H inverse. |
| `g_inv_diag_mode` | `reciprocal` | Diagonal extraction convention for supported G-inverse routes. |
| `implicit_lmp_*` | — | Retained legacy fields. No active genomic implicit solver uses them. |
| `implicit_diag_*` | — | Retained legacy implicit-diagonal fields. |
| `existing_M_matrix_path` | Empty | Retired implicit-genomic matrix field. Nonempty values are rejected. |

### Optional CUDA and true breeding value comparison

The following `[ADVANCED]` settings request CUDA device 0 on a compatible NVIDIA system. CPU is the default when `use_cuda` is omitted. `cuda_devices` accepts a comma-separated device list. This INI option belongs to IF-MME. IF-REML requests GPU acceleration with its own `--gpu` option.

~~~ini
[ADVANCED]
num_threads = 8
use_cuda = true
cuda_devices = 0
cuda_dtype = float64
~~~

The `[TEST]` section can specify columns containing true breeding values (TBVs) for comparison with predicted EBVs. Use a single column for single-trait analysis, or one column per trait in the INI trait order for multi-trait analysis. Select the entry matching your mode.

~~~ini
[TEST]
tbv_col_single = 7
tbv_col_multi = 7,8
~~~

### Data validation and output

Phenotype missing markers include `NA`, `N/A`, `NaN`, `None`, `null`, period, `-999`, `-9999`, `-99999`, and empty fields. Pedigree parents `0`, `0.0` and `-999` represent unknown parents.

`--out results/run1` produces files beginning `results/run1_`. Directory mode writes results inside the selected directory. Prediction writes EBV and applicable fixed-effect and extra-random-effect CSVs plus a diagnostic log. `--inbreeding` writes `*_inbreeding_coefficients.csv`, and `--makeG` writes `*_G_matrix.csv`. Prediction solves MME with known variance parameters. For variance component estimation, run IF-REML.

## Example inputs and outputs

The [example directory](examples/) contains fictional pedigree and phenotype data for a two-trait ABLUP analysis. It has 60 individuals, including 56 with three repeated records each. The model includes a herd fixed effect and permanent environment (PE). IF-REML fits the covariance components, and the IF-MME card uses those values to predict EBVs.

To reproduce the example, place `examples/` next to the installed `bin/` directory and run the commands below. The new output uses `rerun/` so the supplied samples remain available for comparison.

```bash
cd examples
../bin/ifreml --pheno inputs/phenotype.tsv --pedigree inputs/pedigree.tsv \
  --trait 3 4 --fix 2 --random 1 --threads 1 --out rerun/reml/fit
../bin/ifmme --ini prediction.ini --out rerun/mme/pred
```

```powershell
Set-Location .\examples
..\bin\ifreml.exe --pheno inputs/phenotype.tsv --pedigree inputs/pedigree.tsv --trait 3 4 --fix 2 --random 1 --threads 1 --out rerun/reml/fit
..\bin\ifmme.exe --ini prediction.ini --out rerun/mme/pred
```

### Output files

With `--out results/reml/fit`, filenames begin with `fit_` in `results/reml/`. With `--out results/mme/pred`, they begin with `pred_` in `results/mme/`. The model and trait count appear in the solution filenames. The sample folders include the generated CSVs and excerpts from the logs.

| Output | What it contains | Example |
| --- | --- | --- |
| `*_ebv_solutions_*.csv` | Individual IDs, estimated breeding values by trait, and residuals for applicable phenotype records. Single-trait exports also include observed and fitted values. | [REML EBV](examples/results/reml/fit_ebv_solutions_ABLUP_multi.csv) · [MME EBV](examples/results/mme/pred_ebv_solutions_ABLUP_multi.csv) |
| `*_fixed_effects_solutions_*.csv` | Intercepts and estimated coefficients for fixed effects and covariates. In the multi-trait example, `Trait` identifies the trait, `Effect` identifies the term, `Level` identifies a category, and `Solution` is the fitted coefficient. | [REML fixed effects](examples/results/reml/fit_fixed_effects_solutions_ABLUP_multi.csv) · [MME fixed effects](examples/results/mme/pred_fixed_effects_solutions_ABLUP_multi.csv) |
| `*_random_effects_solutions_*.csv` | Solutions for additional random effects when present. `Effect` is the block name, `Level` is the level ID, and `Solution_<trait>` gives its contribution for each trait. | [REML PE](examples/results/reml/fit_random_effects_solutions_ABLUP_multi.csv) · [MME PE](examples/results/mme/pred_random_effects_solutions_ABLUP_multi.csv) |
| `*_variance_components.csv` | The covariance blocks estimated by IF-REML, including animal, residual, and fitted additional random effects. | [Variance components](examples/results/reml/fit_variance_components.csv) |
| `*_ifreml_diagnostic.log` and `*_ifreml_inner_solver.log` | The REML fit and its linear solves. | [REML fit log excerpt](examples/results/reml/fit_ifreml_diagnostic_excerpt.txt) · [REML solver log excerpt](examples/results/reml/fit_ifreml_inner_solver_excerpt.txt) |
| `*_ifblup_diagnostic.log` | The IF-MME prediction run, including its inputs, solver status and outputs. | [MME log excerpt](examples/results/mme/pred_ifblup_diagnostic_excerpt.txt) |
| `*_diagnostics/` | Optional summaries, such as genetic parameters, correlations, and iteration history for a multi-trait REML fit. | [Genetic parameters](examples/results/reml/fit_diagnostics/genetic_parameters_multi_ifreml.csv) · [Correlations](examples/results/reml/fit_diagnostics/correlations_multi_ifreml.csv) · [Iteration history](examples/results/reml/fit_diagnostics/aireml_iteration_history_multi.csv) |

The two programs use the same EBV table layout for the same model and traits. In this excerpt, each row corresponds to a record for `AN005`. The same animal shares its EBVs across all three records. Each residual is the observed value minus the fitted value for that record.

```csv
ID,EBV_t1,EBV_t2,residual_t1,residual_t2
AN005,-1.00068783,0.17101904,0.86144505,-0.02778198
AN005,-1.00068783,0.17101904,-0.14327032,-0.70209102
AN005,-1.00068783,0.17101904,-0.26171968,-0.53753998
```

In the fixed-effect table, the `Herd` coefficient for `H2` is approximately `0.2546` for `t1`, relative to the reference herd `H1`. The random-effect table gives `AN005` a PE solution of approximately `0.0583` for `t1`, which contributes to the fitted values of that individual's records.

The covariance file uses **zero-based** trait positions. In this example, `0` is `t1` and `1` is `t2`. The file stores the lower triangle of each symmetric matrix. Equal indices indicate a variance, and distinct indices indicate a covariance.

```csv
block,trait_i,trait_j,covariance
animal,0,0,1.2803362854
animal,1,0,0.0754532130
animal,1,1,0.2773101406
```

To use that animal block as `G0` in IF-MME, mirror `0.0754532130` into both off-diagonal positions. Use the same procedure for the residual block in `R0` and for `PE` in `random_covariances`. The genetic-parameters CSV summarizes quantities such as phenotypic variance, heritability and repeatability. The correlations CSV gives covariances and correlations by effect and trait pair.

### Reading the logs

| Log section | What to look for |
| --- | --- |
| REML **RUN CONFIGURATION**, **DATA AUDIT**, **MODEL SPECIFICATION** | The requested analysis, loaded records, individual and trait counts, and model effects. |
| REML **RELATIONSHIP CONSTRUCTION**, **REML AND SOLVER CONFIGURATION** | Relationship inputs and construction stages, estimation method, selected trace route, and solver settings. |
| REML **OUTER ITERATIONS** | Parameter states over the fit, score and its uncertainty, the number of stochastic probes, solve work, relative residuals, and iteration time. `NA` marks unavailable fields. |
| REML **CONVERGENCE**, **FINAL ESTIMATES**, **OUTPUTS AND RESOURCES** | The stop reason and convergence flags, estimated components, output paths, and resource use. `RunStatus=completed` records completion. `GeneralConverged` reports convergence of the point estimates. `StrictConverged` reports whether strict REML criteria were met. |
| REML inner solver log | The linear systems solved during estimation and final prediction, solver routes, and solve quality. |
| MME **PARAMETER CARD**, **INPUT DATA AND ALIGNMENT**, **MODEL SPECIFICATION** | The supplied settings, individual matching, and effects used to build the equations. |
| MME **SOLVER ROUTE AND PRECONDITIONER**, **LINEAR SOLVE**, **SOLUTION AND VALIDATION** | The solver used, iteration count, residual tolerance and measured residual, and `SolveStatus`. |
| MME **OUTPUTS AND RESOURCES**, **RUN COMPLETION** | Written outputs, resource use and run status. |
