# IF-REML 与 IF-MME

[English](README.md) · [CAU 基准数据和分析命令](benchmarks/cau/README.zh-CN.md)

**IF-REML 是基于 Inversion-Free 理论开发、面向大规模遗传联合评估的限制性最大似然（REML）方法与软件。** 它用于估计动物模型中的加性遗传、残差和额外随机效应方差。联合分析多个性状时，还可估计性状间的协方差。配套的 IF-MME 根据已知方差参数求解混合模型方程，预测育种值和模型效应。

Inversion-Free 方法通过求解混合模型方程获得 REML 所需的投影运算。迹项可用随机探针估计，也可在估计方法和模型结构满足条件时采用结构迹计算。

| 程序 | 版本 | 用途 |
| --- | --- | --- |
| `ifreml` | IF-REML 1.0.0 | 用 AI-REML 或 EM-REML 拟合动物模型，估计方差和协方差组分。 |
| **ifmme** | IF-MME 1.4.3 | 根据已知方差参数求解混合模型方程并预测估计育种值（EBV）。 |

## 目录

- [支持的分析功能](#支持的分析功能)
  - [REML 估计方法](#reml-估计方法)
  - [动物模型与记录设计](#动物模型与记录设计)
- [支持的平台与下载](#支持的平台与下载)
- [安装与启动](#安装与启动)
  - [Linux x86-64 和 ARM64](#linux-x86-64-和-arm64)
  - [Windows x86-64](#windows-x86-64)
- [可选 GPU 安装](#可选-gpu-安装)
  - [Linux x86-64 安装 NVIDIA CUDA 12](#linux-x86-64-安装-nvidia-cuda-12)
  - [Linux x86-64 安装海光 DCU](#linux-x86-64-安装海光-dcu)
  - [Windows x86-64 安装 NVIDIA CUDA 12](#windows-x86-64-安装-nvidia-cuda-12)
  - [Windows x86-64 使用 Intel Arc](#windows-x86-64-使用-intel-arc)
  - [Windows x86-64 使用 AMD Radeon 780M](#windows-x86-64-使用-amd-radeon-780m)
- [准备分析](#准备分析)
  - [使用 IF-REML 估计方差组分](#使用-if-reml-估计方差组分)
- [IF-REML 参数参考](#if-reml-参数参考)
  - [模型、数据与效应](#模型数据与效应)
  - [初值与多性状协方差](#初值与多性状协方差)
  - [运行、输出与资源参数](#运行输出与资源参数)
  - [迹计算、精度与探针](#迹计算精度与探针)
  - [多性状 AI-REML 拟合停止条件](#多性状-ai-reml-拟合停止条件)
  - [检查点与恢复](#检查点与恢复)
- [IF-MME 命令行与 INI 参数卡](#if-mme-命令行与-ini-参数卡)
  - [命令行参数](#命令行参数)
  - [INI 配置段与默认值](#ini-配置段与默认值)
    - [单性状参数卡](#单性状参数卡)
    - [多性状参数卡](#多性状参数卡)
  - [ADVANCED 参数完整参考](#advanced-参数完整参考)
    - [线程与求解器](#线程与求解器)
    - [预条件器与可选求解功能](#预条件器与可选求解功能)
    - [关系矩阵构建与存储](#关系矩阵构建与存储)
    - [可靠度、谱路线与 CUDA](#可靠度谱路线与-cuda)
    - [外部关系矩阵与旧兼容字段](#外部关系矩阵与旧兼容字段)
  - [CUDA 与真实育种值对照示例](#cuda-与真实育种值对照示例)
  - [数据缺失规则与输出文件](#数据缺失规则与输出文件)
- [示例数据、运行命令与输出](#示例数据运行命令与输出)
  - [输出文件](#输出文件)
  - [查看日志](#查看日志)

## 支持的分析功能

### REML 估计方法

| 方法 | 命令行设置 | 用途 |
| --- | --- | --- |
| AI-REML | `--mode AI` | 默认的方差组分估计方法，使用平均信息矩阵更新方差参数。 |
| EM-REML | `--mode EM` | 使用期望最大化方法估计方差组分。 |
| 联合矩估计（JM） | `--mode JM` | 为适用模型计算初始方差组分。 |
| JM 初始化的 AI-REML | `--mode JMAI` | 对于适用模型，先计算 JM 初值，再进行 AI-REML 拟合。 |

### 动物模型与记录设计

AI-REML 和 EM-REML 均支持下列三类动物模型。具体迹计算与线性求解路线取决于分析设计。

| 动物模型 | 遗传信息 | REML 分析范围 |
| --- | --- | --- |
| ABLUP（A） | 系谱 | 单性状、多性状及其重复力模型 |
| GBLUP（G） | 基因型 | 单性状、多性状及其重复力模型 |
| ssGBLUP（H） | 系谱和基因型的单步联合分析 | 单性状、多性状及其重复力模型，可同时纳入已分型和未分型个体 |

- **单性状与多性状联合分析。** 单性状分析估计各效应的方差。多性状可同时估计性状间的遗传和残差协方差，支持完整或对角协方差结构及逐性状效应设置。
- **重复力与不完整记录。** 同一个体的多次测定可加入永久环境效应（PE），将其与加性遗传效应分别估计。支持每个个体测定次数不等，以及部分记录缺少个别性状的设计。模型还可按性状指定固定效应、协变量和窝效应等其他随机效应。
- **迹计算与算力选择。** 程序根据方法和模型选择适用的随机迹或结构迹路线。结构迹未获准入时可提示后改用随机迹。可选 GPU 后端可加速符合条件的多性状随机迹 AI-REML 探针求解。支持的多性状拟合可保存检查点并从中恢复。
- **遗传参数与育种值。** REML 可输出方差组分、遗传力、重复力、相关系数、育种值及模型效应解。IF-MME 可用已有方差参数或 REML 估计的协方差矩阵开展已知方差预测。 [示例数据、运行命令与输出](#示例数据运行命令与输出)

## 支持的平台与下载

GitHub 发布的 IF-REML 和 IF-MME 每份 PLINK 输入最多支持 30,000 个分型样本。更大规模的分析请联系开发团队。

从 GitHub 仓库的 **Releases** 页面下载对应平台的基础包和依赖文件。每个基础包都包含 ifreml 和 ifmme，并支持 CPU 计算。GPU 计算需要安装对应的驱动和可选 GPU 依赖。

| 平台 | 基础包 | CPU 依赖 | 可选 GPU |
| --- | --- | --- | --- |
| Linux x86-64 | [Linux x86-64 基础包](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-linux-x86_64-cp312-glibc217-261210-release.tar.gz) | [glibc 2.17 运行依赖锁](assets/runtime-glibc217.lock) | NVIDIA CUDA 12 或海光 DCU |
| Linux ARM64 | [Linux ARM64 基础包](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-linux-arm64-cp312-261210-release.tar.gz) | [ARM64 运行依赖锁](assets/arm64-cp312-runtime.lock) | 当前提供 CPU 计算 |
| Windows x86-64 | [Windows x64 基础包](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-windows-x86_64-cp312-261210-release.zip) | [Windows 依赖清单](assets/requirements-windows-x86_64-cp312.txt) | NVIDIA CUDA 12、Intel Arc 或使用匹配 OpenCL 驱动的 Radeon 780M |

三个平台均使用相应平台的 64 位 **CPython 3.12**。Linux x86-64 基础包面向 glibc 2.17 及更高版本。Linux ARM64 安装基线为 Ubuntu 20.04 和 glibc 2.31。Windows 需要 x64 CPython 和 x64 Microsoft Visual C++ Redistributable。[Windows 版 Python](https://docs.python.org/3.12/using/windows.html) · [Microsoft Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)

下载后请使用 [SHA-256 清单](assets/SHA256SUMS)核对基础包和附件。Linux 可运行 sha256sum，PowerShell 可运行 Get-FileHash -Algorithm SHA256。

## 安装与启动

### Linux x86-64 和 ARM64

按 uname -m 选择基础包和依赖锁。Linux 运行环境还需提供共享库 libpython3.12.so.1.0 以及兼容的 C++ 和 OpenMP 运行库。可使用系统已有的支持共享库的 CPython 3.12。若系统发行版提供的 Python 版本较旧，可在用户目录下自行安装合适版本。[Unix 平台上的 Python](https://docs.python.org/3.12/using/unix.html)

在下载目录中，根据平台选择对应的基础包和依赖锁。

~~~bash
# Linux x86-64
archive=ifreml-linux-x86_64-cp312-glibc217-261210-release.tar.gz
lock=runtime-glibc217.lock

# Linux ARM64 改用以下两个文件名
# archive=ifreml-linux-arm64-cp312-261210-release.tar.gz
# lock=arm64-cp312-runtime.lock
~~~

解压基础包并安装 CPU 运行依赖。

~~~bash
mkdir -p ifreml
tar -xzf "$archive" -C ifreml
cp "$lock" ifreml/
cd ifreml

python3.12 -m venv .venv
py="$PWD/.venv/bin/python"
"$py" -m pip install --only-binary=:all: --require-hashes -r "$lock"
~~~

完成基础安装后，CPU 用户可直接配置启动环境。GPU 用户先按[可选 GPU 安装](#可选-gpu-安装)配置对应依赖，再运行相同的启动命令。

~~~bash
py="$PWD/.venv/bin/python"
base=$("$py" -c 'import sys; print(sys.base_prefix)')
site=$("$py" -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
lib=$("$py" -c 'import sysconfig; print(sysconfig.get_config_var("LIBDIR") or "")')
test -f "$lib/libpython3.12.so.1.0" || lib="$base/lib"

export PYTHONHOME="$base"
export PYTHONPATH="$site"
if [ -n "$LD_LIBRARY_PATH" ]; then
    export LD_LIBRARY_PATH="$lib:$LD_LIBRARY_PATH"
else
    export LD_LIBRARY_PATH="$lib"
fi

./bin/ifreml --help
./bin/ifmme --help
~~~

### Windows x86-64

在下载目录的 PowerShell 中解压基础包，创建 CPython 3.12 虚拟环境并安装 Windows 依赖。

~~~powershell
Expand-Archive -LiteralPath .\ifreml-windows-x86_64-cp312-261210-release.zip -DestinationPath .\ifreml
Copy-Item -LiteralPath .\requirements-windows-x86_64-cp312.txt -Destination .\ifreml
Set-Location .\ifreml

py -3.12 -m venv .venv
$python = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $python -m pip install --only-binary=:all: -r .\requirements-windows-x86_64-cp312.txt
~~~

完成基础安装后，CPU 用户可直接配置启动环境。GPU 用户先按[可选 GPU 安装](#可选-gpu-安装)配置依赖，再运行下面的命令。该启动设置也会将 NVIDIA 运行库 wheel 中的 DLL 目录加入当前进程的搜索路径。

~~~powershell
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
~~~

以上环境变量只对当前终端窗口有效。切换 Python 环境后，请新开终端，并根据新环境重新设置启动变量。

## 可选 GPU 安装

公开命令行参数 ifreml --gpu 会为支持的多性状随机迹 AI-REML 探针求解请求 GPU 加速。程序依次检查 NVIDIA CUDA、海光 DCU 和受支持的集成 GPU。谱预条件默认开启。若兼容的 GPU 路径不可用，程序会说明原因并继续 CPU 求解。GPU 依赖独立安装，不包含在基础包的 CPU 依赖中。

### Linux x86-64 安装 NVIDIA CUDA 12

安装兼容的 NVIDIA 驱动、CUDA 12 运行时及 NVRTC。解压 [Linux CUDA 附件](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-cuda12-linux-x86_64-cp312-261210.zip)，并在基础环境中按其依赖锁安装组件。[NVIDIA CUDA 兼容性](https://docs.nvidia.com/deploy/cuda-compatibility/minor-version-compatibility.html)

~~~bash
./.venv/bin/python -m pip install --require-hashes --no-deps --only-binary=:all: \
  -r /path/to/cuda-addon/requirements-cuda12-cp312.lock
~~~

### Linux x86-64 安装海光 DCU

安装与设备匹配的海光驱动，并加载集群提供的 DTK 26.04 / HIP 6.3.26113 环境。完成 CPU 依赖安装后，解压海光 DCU 附件并安装其中的 wheel。 [海光 DCU 附件](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-dcu-dtk26.04-linux-x86_64-cp312-261210.zip)

~~~bash
./.venv/bin/python -m pip install --no-index --no-deps /path/to/dcu-addon/wheels/*.whl
~~~

NVIDIA 和海光 CuPy 依赖使用不同的运行时环境，请分别创建环境。

### Windows x86-64 安装 NVIDIA CUDA 12

安装兼容的 NVIDIA 驱动。将 Windows CUDA 附件解压到基础包目录下的 `cuda-addon/`，再安装 CUDA 12 Python 运行依赖。 [Windows CUDA 附件](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-cuda12-windows-x86_64-cp312-261210.zip)

~~~powershell
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r .\cuda-addon\requirements-windows-cuda12-cp312.txt
~~~

### Windows x86-64 使用 Intel Arc

本版支持下表所列 H 系列处理器的 Intel Arc 核显。每代列出一个参考驱动版本，取自该代的代表性实测机。

| 处理器代际 | 支持的处理器 | 核显 | 本代实测参考驱动 |
| --- | --- | --- | --- |
| Intel Core Ultra Series 1（100 系列，Meteor Lake） | Intel Core Ultra 5 125H、Intel Core Ultra 7 155H、Intel Core Ultra 9 185H | Intel Arc Graphics | `32.0.101.9175`（Core Ultra 5 125H） |
| Intel Core Ultra Series 2（200H 系列，Arrow Lake-H） | Intel Core Ultra 5 225H、Intel Core Ultra 7 255H、Intel Core Ultra 9 285H | 225H 搭载 Intel Arc 130T，255H 和 285H 搭载 Intel Arc 140T | `32.0.101.6554`（Core Ultra 5 225H、Arc 130T） |
| Intel Core Ultra Series 3（300 系列，Panther Lake） | Intel Core Ultra 5 338H、Intel Core Ultra X7 358H、Intel Core Ultra X9 388H | 338H 搭载 Intel Arc B370，358H 和 388H 搭载 Intel Arc B390 | `32.0.101.8991`（Core Ultra 5 338H、Arc B370） |

300 系列的实测机搭载 10 个 Xe 核心的 Arc B370。Arc B390 有 12 个 Xe 核心，采用相同的 Xe3 核显架构，因此纳入支持范围。兼容性保证以表中型号为限，其他 Core Ultra 型号（包括 U、V 等非 H 系列）尚未完成逐型号验证。 [Intel 第一代规格](https://www.intel.com/content/www/us/en/ark/products/codename/90353/products-formerly-meteor-lake.html) · [Intel 第二代规格](https://www.intel.com/content/www/us/en/products/details/processors/core-ultra/series-2/products.html) · [Intel 第三代规格](https://www.intel.com/content/www/us/en/ark/products/codename/237132/products-formerly-panther-lake.html) · [Intel Xe 架构说明](https://dgpu-docs.intel.com/overview/support-matrix/omix-support-matrix.html)

安装支持 OpenCL 的 Intel 显卡驱动。将 Intel Arc 附件 ZIP 放进基础包目录并解压，使附件的 `lib/` 合并到同名目录，再将依赖安装到同一个 Python 环境。 [Intel Arc 附件](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-intel-xpu-windows-x86_64-261210-validation.zip) · [Intel Arc 驱动](https://www.intel.com/content/www/us/en/download/785597/intel-graphics-software.html)

~~~powershell
Expand-Archive -LiteralPath .\ifreml-intel-xpu-windows-x86_64-261210-validation.zip -DestinationPath .
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r .\requirements-intel-xpu.txt
~~~

### Windows x86-64 使用 AMD Radeon 780M

AMD 核显兼容性保证限于 Radeon 780M。实测代表机为 AMD Ryzen 8000 系列（Hawk Point）的 AMD Ryzen 7 8745HS，Windows 显示驱动版本为 `32.0.32029.2010`。其他 AMD 核显平台尚未验证，包括搭载 Radeon 8060S 的 AMD Ryzen AI Max+ 395。 [AMD Ryzen 7 8745HS 规格](https://www.amd.com/en/products/processors/laptop/ryzen/8000-series/amd-ryzen-7-8745hs.html) · [AMD Ryzen AI Max+ 395 规格](https://www.amd.com/en/support/downloads/drivers.html/processors/ryzen/ryzen-ai-max-series/amd-ryzen-ai-max-plus-395.html)

此附件适用于 OpenCL 设备名为 `gfx1103`、OpenCL 驱动为 `3686.0 (PAL,LC)`、OpenCL C 版本为 2.0 的 Radeon 780M。程序加载前会核对包内清单中的完整设备身份。更换设备或驱动后，请使用与新环境匹配的附件。 [Radeon 780M 附件](https://github.com/WangSonglin992/Inversion-Free-REML/releases/download/v1.0.0/ifreml-radeon-780m-windows-x86_64-opencl3686-261211.zip)

将附件 ZIP 放入解压后的 Windows 基础包目录，在设置程序的 Python 启动环境前运行下列命令。

~~~powershell
Expand-Archive -LiteralPath .\ifreml-radeon-780m-windows-x86_64-opencl3686-261211.zip -DestinationPath .
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r .\requirements-amd-radeon.txt
~~~

完成 Windows 启动设置后，给支持的多性状随机迹 AI-REML 命令添加 `--gpu`。

## 准备分析

IF-REML 的表型文件需要包含表头，个体 ID 默认在第 1 列。所有 CLI 列号均从 **1** 开始计数。系谱文件包含表头，个体、父本、母本列依次为 ID、Sire、Dam。PLINK 二进制基因型输入使用同一个文件前缀下的 .bed、.bim 和 .fam 文件。不同输入中的个体 ID 应一致。重复测量数据按记录存放，每条表型记录占一行。

省略关系模型时，程序根据关系输入自动选择模型。

| 提供的关系资料 | 自动选择的模型 |
| --- | --- |
| 系谱 | ABLUP |
| PLINK 二进制基因型文件 | GBLUP |
| 系谱和 PLINK 二进制基因型文件 | ssGBLUP |

### 使用 IF-REML 估计方差组分

假设 `phenotype.tsv` 的列为 `ID、Herd、Age、Yield、Fat、Litter`。下面的命令分别演示单性状 ABLUP 的 AI-REML、双性状 ssGBLUP 重复力模型的 AI-REML，以及双性状 ABLUP 重复力模型的 EM-REML。Windows 可使用 `.\bin\ifreml.exe`，其余参数相同。

~~~bash
./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv \
  --trait 4 --fix 2 --cov 3 --out results/yield

./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv --bed genotypes \
  --trait 4 5 --fix 2 --cov 3 --random 1 --out results/two_traits

./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv \
  --mode EM --trait 4 5 --fix 2 --cov 3 --random 1 --out results/two_traits_em
~~~

GBLUP 使用 `--bed genotypes` 作为关系输入。`--random 1` 把个体 ID 列作为重复记录的永久环境分组。如果要建模窝效应，可用 `--random 6` 指定窝号列。对第二条命令这样的兼容多性状 AI-REML 分析，可添加 `--gpu` 请求随机迹探针加速。

## IF-REML 参数参考

下列表格覆盖发行版 `ifreml --help` 所列的公开命令行参数。

### 模型、数据与效应

IF-REML 的列号从 1 开始。表型文件需有表头，个体 ID 在第 1 列。系谱文件包含个体、父本和母本列。PLINK 输入须包含同一前缀下的 `PREFIX.bed`、`PREFIX.bim`、`PREFIX.fam`。相对路径按当前工作目录解析。

| 选项 | 别名 | 作用与要求 | 默认值或适用范围 |
| --- | --- | --- | --- |
| `-p FILE` | `--pheno FILE` | 表型文件。 | 必填。须有表头，ID 在第 1 列。 |
| `-t COL ...` | `--trait`、`--pheno-pos` | 一列表示单性状，两列或更多表示多性状。列的填写顺序决定协方差矩阵和结果的性状顺序。 | 省略时为第 9 列。 |
| `-b PREFIX` | `--bed`、`--geno` | PLINK bed/bim/fam 前缀。 | GBLUP 和 ssGBLUP 必填。 |
| `--pedigree FILE` | — | 系谱文件，列含个体、父本、母本。 | ABLUP 和 ssGBLUP 必填。 |
| `--relationship-model MODEL` | — | 选择 `auto`、`ablup`、`gblup` 或 `ssgblup`。自动模式下，单独系谱为 ABLUP、单独 PLINK 为 GBLUP、两者同时提供为 ssGBLUP。 | `auto`。普通分析中，提供系谱同时指定 GBLUP 时会解析为 ssGBLUP。 |
| `--g-bending VALUE` | — | 覆盖显式 G 的对角弯曲值，须为有限非负数。GBLUP 在构建时应用，ssGBLUP 在尺度匹配与混合后应用。 | 省略时使用模型的默认设置。 |
| `-f COLS ...` | `--fix`、`--fixed` | 固定效应列。逗号分隔一个性状中的列，空格分隔不同性状。一组可广播至所有性状，`0` 表示无此效应。 | 无额外固定效应。 |
| `-c COLS ...` | `--cov`、`--covar` | 协变量列，分组规则同固定效应。 | 无。 |
| `-r COLS ...` | `--random` | 额外随机效应分组列，例如永久环境或窝号。各位置对应不同随机效应块。`0` 表示对应位置无此效应。 | 无额外随机效应。 |
| `-m MODE` | `--mode` | 选择 `AI`、`EM`、`JM` 或 `JMAI`。AI 运行 AI-REML，EM 运行 EM-REML，JM 计算初值，JMAI 由 JM 初值开始 AI-REML。单性状 JM 初始化如包含 PE，须使用个体 ID 列。 | 省略或留空为 AI。JM 仅计算初始化值。 |

假设第 1 列是个体 ID，第 2、3、4 列分别是群别、年龄及季节，第 9、10 列是两个性状。下面的命令为第一个性状设置群别和季节，为第二个性状设置群别。年龄和个体 PE 用于两个性状。

~~~bash
./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv --bed genotypes \
  --trait 9 10 --fix 2,4 2 --cov 3 --random 1
~~~

若第 7 列为窝号，`--trait 9 10 11 --random 1,7 1,7 1,0 --random-effect-names PE Litter` 为三个性状都设置个体 PE，仅为前两个性状设置窝效应。第三组中的 `0` 保留窝效应的位置。

### 初值与多性状协方差

| 选项 | 作用 | 默认值或适用范围 |
| --- | --- | --- |
| `--h2 VALUE` | 自动方差初始化的遗传力初值，例如 `--h2 0.25`。 | `0.30`。JM、显式矩阵或恢复状态可提供初始值。 |
| `--random-ratios VALUE ...` | 按 `--random` 顺序给额外随机效应的初始方差/残差方差比例。 | 仅单性状初值设置。 |
| `--record-policy POLICY` | 对多性状 GBLUP 中符合条件的未映射记录，选择 `drop_unmapped` 或 `keep_fixed_residual`。后者保留合格记录用于固定效应和残差部分。 | `drop_unmapped`。 |
| `--g0 ROW ...` | 动物遗传协方差初值。每个 token 是一行，逗号分隔矩阵值。 | 多性状选项。填写时要同时填写 `--r0`。二者都省略则自动初始化。 |
| `--r0 ROW ...` | 残差协方差初值，每个 token 填一行。 | 多性状选项，与 `--g0` 成对填写。 |
| `--cov-structure TYPE` | 动物和残差协方差结构：`full` 或 `diagonal`。不设置额外随机块结构。 | `full`。 |
| `--residual-covariance-blocks GROUP ...` | 按 `--trait` 顺序从 1 编号，且每个性状位置恰好出现一次。组内估计协方差，组间固定为 0。 | 多性状选项，要求 `--cov-structure full`。五性状示例为 `--residual-covariance-blocks 1,2 3,4,5`。 |
| `--random-effect-names NAME ...` | 按 `--random` 列顺序命名额外随机效应块。 | ID 列默认名为 `PE`，其他列默认使用表头名。 |
| `--random-covariance NAME ROW ...` | 设置命名随机效应块的协方差初值，每个 token 对应一行，每个块重复使用一次该选项。 | 自动初始化时省略全部。手动初始化时给全 G0、R0 和每个命名块；非零非对角值要求该块结构为 `full`。 |
| `--random-covariance-structure NAME TYPE` | 将一个命名额外随机块设为 `diagonal` 或 `full`。 | `diagonal`。需估计块内性状协方差时选 `full`。 |

下面的三性状示例将性状 1、2 放入同一个残差块，性状 3 放入另一个残差块。动物与 PE 使用完整协方差矩阵。

~~~bash
./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv --bed genotypes \
  --trait 9 10 11 --fix 4,5 4 0 --cov 6 --random 1 --random-effect-names PE \
  --cov-structure full --residual-covariance-blocks 1,2 3 \
  --g0 0.90,0.20,0.10 0.20,0.70,0.08 0.10,0.08,0.50 \
  --r0 1.20,0.12,0.00 0.12,1.00,0.00 0.00,0.00,0.80 \
  --random-covariance PE 0.30,0.05,0.02 0.05,0.25,0.01 0.02,0.01,0.20 \
  --random-covariance-structure PE full --out results/three-trait
~~~

使用自动初值时，同时省略 `--g0`、`--r0` 和所有 `--random-covariance`。效应组中的单独 `0` 表示对应性状无该效应。初始矩阵的非对角值作为协方差起点。模型结构选项决定实际估计哪些协方差。

### 运行、输出与资源参数

| 选项 | 作用 | 默认值或适用范围 |
| --- | --- | --- |
| `--out PREFIX`、`-o` | 输出前缀，可同时包含目录，例如 `--out results/run1`。 | 省略时为 `outputs`。已有目录或以路径分隔符结束时按目录处理。 |
| `--threads N`、`-n` | CPU 线程硬上限，例如 `--threads 8`。 | 省略时按 Slurm 分配和 CPU 亲和性选择，最多 16。 |
| `--gpu` | 为支持的多性状随机迹 AI-REML 探针求解请求 GPU。优先 CUDA、HIP/DCU、受支持核显。 | 可选。无可用 GPU 时提示并继续 CPU 求解。 |
| `--jm-checkpoint-variant VARIANT` | 在 `fixed1024_v0_2`、`checkpoint_early_stop_v1` 中选择 JM/JMAI 初值策略。 | 默认 `fixed1024_v0_2`，该值参与检查点策略核对。 |
| `--ped-gen N` | ssGBLUP 系谱回溯代数。 | `3`。`0` 表示完整目标祖先闭包。 |
| `--if-evd-mem-gib GIB` | 求解和结构迹的内存预算。 | 省略时按可用资源自动选择。 |
| `--ai-structural-work-limit-flops FLOPS` | 限制已计量结构迹阶段的工作量。 | 省略时用路线默认值，手动设置须为正整数。 |
| `-h`、`--help` | 显示全部可见 IF-REML CLI 参数帮助后退出。 | 不运行分析。 |

三性状共享效应且采用自动协方差初始化时，可使用以下简化命令。

~~~bash
./bin/ifreml --pheno phenotype.tsv --pedigree pedigree.tsv --bed genotypes \
  --trait 9 10 11 --fix 4 --cov 6 --random 1 --out results/three-trait
~~~

对于一个额外随机效应的单性状模型，可加 `--h2 0.30 --random 1 --random-ratios 0.25` 配置遗传力和 PE 初值。ssGBLUP 中可用 `--ped-gen 0 --threads 8 --if-evd-mem-gib 16` 请求完整祖先闭包、8 线程上限和 16 GiB 内存预算。结构迹工作量上限使用正整数，例如 `--ai-structural-work-limit-flops 1000000000000`。

### 迹计算、精度与探针

| 参数 | 默认值和适用范围 | 作用 |
| --- | --- | --- |
| `--trace {random,structural}` | 省略时自动选择 | AI 和 JMAI 默认使用随机迹。EM 省略时，单性状 ABLUP 和 GBLUP 按各自默认策略执行，单性状 ssGBLUP 和多性状 EM 默认使用随机迹。结构迹要求模型和资源符合准入条件，拟合前未获准入时会提示并改用随机迹。 |
| `--ai-probes N` | 多性状随机迹：`20` | 多性状随机迹首批探针数。 |
| `--ai-max-probes N` | 多性状 AI 随机迹：`80` | 自适应迹计算可使用的探针数量上限。拟合可能在达到上限前停止。 |
| `--ai-probe-batch N` | `20` | 多性状 AI 自适应扩展时，每批新增的随机探针数。 |
| `--ai-seed N` | `20260725` | 多性状随机探针的随机种子。需要复用相同的初始探针序列时可固定此值。 |
| `--ai-solve-rel-res-tol X` | `1e-7` | 单性状和多性状 REML 内层线性方程求解的最大相对残差。外层方差组分拟合使用 `--ai-tol`。 |
| `--ai-objective-lanczos-steps N` | 单性状：`16`。多性状：`32`。 | 随机 SLQ 目标近似使用的 Lanczos 最大深度。目标标准误和不确定性界限会另外记录。 |

多性状 AI 拟合可用 `--trace random --ai-probes 32 --ai-max-probes 128 --ai-probe-batch 32 --ai-seed 17` 指定随机迹、首批 32 个探针、每批增加 32 个、总上限 128 个。使用 SLQ 目标的路线还可用 `--ai-objective-lanczos-steps 48 --ai-solve-rel-res-tol 1e-8` 设置 48 步 Lanczos 上限和 `1e-8` 的内层相对残差上限。

### 多性状 AI-REML 拟合停止条件

以下参数用于设置方差组分外层拟合。内层线性方程残差仍使用 `--ai-solve-rel-res-tol` 设置。

| 参数 | 默认值和适用范围 | 作用 |
| --- | --- | --- |
| `--ai-maxit N` | 单性状 AI：`20`。单性状 EM：`180`。多性状：`50`。 | 外层拟合上限。新的 EM 路线按评估过的协方差状态计数，包含返回状态，上限为 200。JMAI 对后续 AI-REML 拟合使用该限制。 |
| `--ai-tol X` | 普通单性状：`5e-3`。多性状：`1e-5`。 | 外层拟合容差。EM-REML 使用专属的默认停止容差。显式传入 `--ai-tol` 会覆盖该默认值。EM 默认单性状为 `5e-3`，多性状为 `1e-5`。多性状 AI 的停止条件见下文。 |
| `--ai-objective-change-stop {on,off}` | 多性状 AI-REML：`on` | 对符合条件的精确迹路线，目标或得分变化及证书化预测改进量进入 `--ai-tol` 容差时，目标变化条件可参与严格收敛判定。适用于多性状 AI-REML。设为 `off` 时使用严格得分收敛判据。 |
| `--ai-parameter-stationary-stop {on,off}` | 多性状 AI-REML：`on` | 随机迹路线下，若所有方差组分在连续要求轮数的接受更新中相对变化均在带宽内，或到达轮次上限，拟合按参数平稳策略停止。日志记录停止原因，且此停止状态的 `converged=false`。适用于多性状 AI-REML。 |
| `--ai-parameter-stationary-band X` | `1e-3` | 判断逐轮参数变化的相对带宽。每个分量的变化都须在此带宽内，平稳轮计数才会增加。 |
| `--ai-parameter-stationary-patience N` | `10` | 触发多性状参数平稳停止所需的连续接受更新次数。 |
| `--ai-parameter-stationary-round-cap N` | `60` | 多性状参数平稳策略的轮次上限。只有它小于 `--ai-maxit` 时才可能提前触发。 |
| `--ai-parameter-stationary-abs-floor-ratio X` | `1e-6` | 评估接近零的方差或协方差分量相对变化时使用的尺度自适应绝对下限比例。 |
| `--ai-gradient-snr-stop {on,off}` | 多性状 AI-REML：`on` | 随机迹路线下按自由参数方向计算 `abs(score_i) / SE_i`。所有方向均低于阈值时拒绝该步，并可请求新增探针。连续达到噪声下限的轮数满足要求，或在噪声下限处用完探针预算时，按一般收敛停止。 |
| `--ai-gradient-snr-ratio R` | `2.0` | 方向得分噪声比的停止阈值。 |
| `--ai-gradient-snr-patience N` | `10` | 探针预算尚未耗尽时，达到噪声下限停止所需的连续判定次数。 |

仅需降低外层迭代轮数时，可加入 `--ai-maxit 30`，其余拟合控制继续使用默认设置。需要改变多性状 AI 随机迹噪声停止规则时，可显式指定 `--ai-gradient-snr-stop off --ai-maxit 80`。由于这些设置会改变外层停止条件，建议随结果一并记录。

例如，`--ai-maxit 80 --ai-parameter-stationary-band 0.002 --ai-parameter-stationary-round-cap 40` 把外层上限设为 80、平稳带宽设为 `0.002`、平稳策略的轮次上限设为 40。拟合还可能因其他条件提前停止。

### 检查点与恢复

| 参数 | 适用范围 | 作用 |
| --- | --- | --- |
| `--checkpoint FILE` | 支持的多性状拟合 | 每次接受参数更新后写入拟合检查点。 |
| `--resume` | 必须配合 `--checkpoint` 使用 | 从指定检查点恢复多性状拟合。 |

恢复时保持输入、性状顺序、关系资料、协方差初值、估计方法及检查点记录的策略设置一致。下例在 `bin/` 同级的 `examples/` 目录运行。先评估两个 EM 协方差状态，再从检查点恢复并将外层上限调整到三个。为恢复后的结果指定另一输出前缀，便于保留第一段的结果。

~~~bash
mkdir -p results
../bin/ifreml -p inputs/phenotype.tsv --pedigree inputs/pedigree.tsv -t 3 4 \
  -f 2 -r 1 --mode EM --trace random --ai-maxit 2 \
  --checkpoint results/em-state.json --out results/em-part
../bin/ifreml -p inputs/phenotype.tsv --pedigree inputs/pedigree.tsv -t 3 4 \
  -f 2 -r 1 --mode EM --trace random --ai-maxit 3 \
  --checkpoint results/em-state.json --resume --out results/em-resumed
~~~

## IF-MME 命令行与 INI 参数卡

IF-MME 是发行包中的已知方差预测程序。它根据给定的方差组分求解混合模型方程，支持单性状和多性状 ABLUP、GBLUP、ssGBLUP。

### 命令行参数

Linux 使用 `./bin/ifmme`，Windows PowerShell 使用 `.\bin\ifmme.exe`。

| 参数 | 正常预测必需 | 说明 |
| --- | --- | --- |
| `--ini INI` | 是 | 读取 INI 预测参数卡。 |
| `--out PREFIX` | 否 | 为预测或独立工具设置路径和文件名前缀。例如 `results/run1` 生成 `results/run1_ebv_solutions_ABLUP_multi.csv` 等文件。已有同名前缀结果会被保护。 |
| `--output DIR` | 否 | 设置输出目录。与 `--out` 同时给出时，`--out` 优先。 |
| `--inbreeding PED_FILE` | 独立工具 | 单独计算系谱近交系数后退出，必须提供系谱文件。 |
| `--makeG` | 独立工具 | 从 PLINK 二进制数据构建显式 G 矩阵后退出，必须与 `--bfile` 配合。 |
| `--bfile PREFIX` | 与 `--makeG` 配合 | PLINK 文件前缀，不含 `.bed`、`.bim`、`.fam`。 |
| `--help`、`-h` | 否 | 显示帮助。 |
| `--version`、`-v` | 否 | 显示版本。 |
| `--about` | 否 | 显示程序信息。 |

每条命令执行一种操作。普通预测使用 `--ini`。`--makeG` 和 `--inbreeding` 是独立工具。卡片路径及卡片内的相对路径按启动命令时的当前工作目录解析。`--out` 按文件名前缀写出 `PREFIX_<result>.csv` 和 `<prefix>_diagnostics/`。输出参数指向已存在目录或以目录分隔符结尾时采用目录模式。未设置 `--out` 和 `--output` 时，程序使用 `GENERAL.output_dir`，该项为空时在 INI 所在目录下生成带时间戳的结果目录。

~~~bash
./bin/ifmme --ini prediction.ini --out results/run1
./bin/ifmme --inbreeding inputs/pedigree.tsv --out results/pedigree
./bin/ifmme --makeG --bfile inputs/genotypes --out results/G_matrix.csv
~~~

### INI 配置段与默认值

参数卡使用 UTF-8 编码。数据列号从 1 开始，包含 ID 列。

| 配置段 | 必填项 | 可选项及默认值 |
| --- | --- | --- |
| `[GENERAL]` | — | `mode=single`，`relation_model=auto`，`output_dir=`（空）。 |
| `[PATHS]` | `phenotype_file` | `pedigree_file=`，`bed_file_basename=`。BED 项填不带扩展名的 PLINK 前缀。 |
| `[COLUMNS]` | — | `pheno_col_id=1`，`ped_col_id=1`，`ped_col_sire=2`，`ped_col_dam=3`。 |
| `[MODEL_PARAMS_SINGLE]` | 单性状必需 `trait_col` | `h2=0.5`，`fixed_effects=`，`covariates=`，`random_effects=`，`random_ratios=`。 |
| `[MODEL_PARAMS_MULTI]` | 多性状已知方差预测必需 `G0` 和 `R0` | `random_effect_names=`，`random_covariances=`，`record_policy=drop_unmapped`。 |
| 每个性状一个 `[Tn]` 或 `[Trait_name]` 段 | 每段必需 `trait_col` | 可设 `fixed_effects`、`covariates`、`random_effects`、`random_ratios`。 |
| `[ADVANCED]` | — | 求解器、关系构建、矩阵存储、GPU 和诊断选项。普通预测可省略。 |
| `[TEST]` | — | 可选 `tbv_col_single`、`tbv_col_multi`，用于和真实育种值比较。 |

`relation_model=auto` 时，只有系谱选 ABLUP，只有 PLINK 选 GBLUP，系谱和 PLINK 同时提供则选 ssGBLUP。表型、系谱和基因型 ID 必须一致。

#### 单性状参数卡

`trait_col` 指定响应性状列。`h2` 是预测时使用的已知遗传力，取值须严格在 0 和 1 之间。`random_ratios` 按额外随机效应的有效列顺序填写已知方差与残差方差之比，例如 `0.25` 表示该效应的方差是残差方差的四分之一。将以下参数卡保存为 `examples/prediction-single.ini`，使用随包的 `ID、Herd、t1、t2` 四列表型。这里用个体 ID 给同一个体的重复记录设置 PE 分组。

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

#### 多性状参数卡

每个性状设置一个小节，文件中各小节出现的顺序决定所有协方差矩阵的行列顺序。也可使用 `[Trait_Yield]` 这样的命名小节来为性状指定输出标签。分类固定效应列填在 `fixed_effects`，数值协变量列填在 `covariates`，额外随机效应分组列填在 `random_effects`。同一性状的多个列号用逗号分隔。某性状缺少一个额外随机效应时，在该位置填 `0`。

`G0` 为动物遗传协方差矩阵，`R0` 为残差协方差矩阵。两个矩阵均须对称正定，维度与性状数一致。`random_effect_names` 按块顺序填写名称，`random_covariances` 以字典给每个命名块提供完整协方差矩阵。可选的逐性状 `random_ratios` 按该性状实际启用的额外随机效应顺序填写。本卡使用一个双性状 PE 协方差块。 [下载双性状参数卡](examples/prediction.ini)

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

上述参数卡使用系谱执行 ABLUP。在 `[PATHS]` 中增填 `bed_file_basename = inputs/genotypes`，并保留系谱路径，即可自动选择 ssGBLUP。关系输入只有 BED 前缀时，自动选择 GBLUP。两种基因组模型都保留性状小节和已知协方差矩阵。

在安装目录中，把 `examples/` 放在 `bin/` 同级，然后运行下列命令之一。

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

### ADVANCED 参数完整参考

普通预测可以省略 `[ADVANCED]`。以下是参数卡读取器的默认值。是否生效由模型和求解路线决定。

#### 线程与求解器

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `num_threads` | 自动，上限 16 | 依据 Slurm 分配和 CPU 亲和性设置 CPU 线程硬上限，显式数字设置此上限。 |
| `solver_thread_policy` | `auto` | `auto` 在上限内标定团队规模，`fixed` 使用该上限而不标定。 |
| `solver_thread_tuning_budget_sec` | `1.0` | 自动线程标定秒数，须为正数。 |
| `solver_strategy` | `auto` | 自动选择 ABLUP 或显式基因组路线，基因组 `implicit` 不受支持。 |
| `max_solver_iterations` | `15000` | 各 PCG 阶段共享的总迭代预算。 |
| `final_rtol`、`final_atol` | `1e-6`、`1e-6` | 最终相对和绝对残差阈值。 |

#### 预条件器与可选求解功能

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `preconditioner_mode` | `jacobi` | 主迭代路线的预条件请求。 |
| `apy_core_size` | `0` | APY 核心大小，0 为自动选择。 |
| `preconditioner_memory_budget_gb` | `0` | 预条件器预算，0 为自动处理。 |
| `preconditioner_memory_budget_ratio` | `0.25` | 可用内存用于预条件器预算的比例。 |
| `preconditioner_min_core_size` | `1` | APY 核心最小大小。 |
| `preconditioner_omega_gen`、`preconditioner_omega_nongen` | `0.9`、`1.0` | 预条件器对已分型和未分型区块的权重。 |
| `force_simple_diag_preconditioner` | `false` | 在支持的路线请求简单对角预条件。 |
| `enable_augmentation` | `auto` | 自动选择可用的扩充路线。也接受 `true`、`false`。 |
| `augmentation_basis_mode` | `ssgblup_blocks` | 扩充使用的基向量构建方式。 |
| `augmentation_max_vectors`、`augmentation_stage_limit` | `2`、`2` | 扩充向量和阶段上限。 |
| `enable_deflation`、`enable_schur_elim`、`enable_r_prewhiten` | `false` | 在支持路线请求 deflation、Schur 消元或残差预白化。 |
| `approximate_preconditioner` | `false` | 允许支持的近似预条件器。 |
| `multi_trait_coupled_precond` | `false` | 请求支持的多性状耦合预条件。 |
| `multi_trait_coupling_rank` | `0` | 性状耦合预条件秩。 |
| `multi_trait_coupling_source`、`multi_trait_coupling_scale` | `g0_inv`、`weighted` | 性状耦合信息源和缩放方式。 |
| `precond_size_threshold` | `20000` | 自动选择预条件器的规模阈值。 |
| `stage2_plateau_window`、`stage2_plateau_tol`、`stage2_plateau_check_interval` | `200`、`1e-4`、`10` | Stage 2 平台检测窗口、容差和检查间隔。 |

#### 关系矩阵构建与存储

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `g_load_strategy` | `auto` | G 加载策略，可设 `auto`、`in_memory` 或 `memmap`。 |
| `g_mem_threshold_ratio` | `0.5` | 自动选择 G 加载方法的内存阈值比例。 |
| `block_size_G` | `110000` | 构建 G 的分型标记分块大小。 |
| `enable_matrix_storage` | `auto` | 自动选择矩阵存储，可设 `true/false/auto`。 |
| `matrix_storage_dtype` | `auto` | G 存储格式，可选 `auto`、`float64`、`int2`。 |
| `g_memmap_filename`、`overwrite_g_memmap` | `G_matrix_memmap_temp.dat`、`true` | Memmap 文件名及覆盖开关。 |
| `existing_G_matrix_path` | 空 | 指定现有显式 G 文件。 |
| `bed_count_A1`、`standardize_covariates` | `false`、`false` | 是否按 PLINK A1 等位基因计数、是否标准化数值协变量。 |
| `g_bending_build`、`apply_g_bending_build` | `0.0`、`false` | G 构建阶段的 bending 值和启用开关。 |
| `g_blending_alpha` | `0.05` | 基因组关系混合权重。 |
| `g_bending_ssgblup` | `0.0` | 单步 H 整合后的 bending 值。 |
| `explicit_A22` | `auto` | 自动选择 A22 表示。 |
| `missing_rate_threshold_geno`、`missing_rate_threshold_pheno` | `0.1`、`0.5` | 基因型和表型缺失率阈值，表型阈值须在 0 到 1 之间。 |
| `max_genotyped_individuals` | `30000` | 适用数据路线接收的已分型个体上限。 |

#### 可靠度、谱路线与 CUDA

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `calc_reliability` | `false` | 在支持路线上计算可靠度。 |
| `hutchinson_probes` | `32` | 可靠度迹估计的探针数。 |
| `cg_rtol_hutch`、`cg_maxiter_hutch` | `1e-5`、`2000` | 可靠度求解容差和迭代上限。 |
| `write_inbreeding_file` | `false` | 有近交系数时写出近交文件。 |
| `ssif_spectral_pcg` | `off` | 单性状 ssGBLUP 谱 PCG 策略，可选 `off`、`auto`、`on`。 |
| `ssif_spectral_pedigree_probes` | `12` | 谱预条件的系谱探针数。 |
| `ssif_spectral_min_expected_rhs` | `8` | 自动准入所需的最小预期右端项数量。 |
| `ssif_spectral_min_speedup` | `1.30` | 自动启用谱路线所要求的预测最低加速比。 |
| `ssif_eta_operator` | `off` | 单性状 ssGBLUP eta 算子，可设 `off` 或 `on`。 |
| `ssif_deflation_rank` | `0` | 单性状 ssGBLUP 降维秩。0 不请求显式秩。 |
| `use_cuda` | `false` | 显式请求兼容的 IF-MME CUDA 路线。默认不自动启用。 |
| `cuda_devices` | 空 | 可选 CUDA 设备列表。 |
| `cuda_dtype`、`cuda_use_nccl` | `float64`、`true` | CUDA 运算精度及多 GPU 集合通信开关。 |

#### 外部关系矩阵与旧兼容字段

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `use_external_H_inv` | `false` | 在支持路线中使用外部 H 逆矩阵。 |
| `external_H_inv_path`、`external_H_inv_format` | 空、`npy` | 外部 H 逆矩阵文件和格式。 |
| `g_inv_diag_mode` | `reciprocal` | 相关 G 逆路线的对角提取模式。 |
| `implicit_lmp_*` | — | 为兼容而保留的旧字段。当前没有活动的隐式基因组求解路线。 |
| `implicit_diag_*` | — | 保留的旧隐式对角字段。 |
| `existing_M_matrix_path` | 空 | 已停用的隐式 M 矩阵路径，非空时被拒绝。 |

### CUDA 与真实育种值对照示例

以下 `[ADVANCED]` 设置在兼容的 NVIDIA 环境中请求 CUDA 设备 0。省略 `use_cuda` 时默认使用 CPU。多个设备编号用逗号分隔。这里的 INI 选项用于 IF-MME，IF-REML 使用自己的 `--gpu` 参数。

~~~ini
[ADVANCED]
num_threads = 8
use_cuda = true
cuda_devices = 0
cuda_dtype = float64
~~~

需要将预测 EBV 与表型文件中已有的真实育种值（TBV）对照时，可填写 `[TEST]`。单性状填写一列，多性状按 INI 的性状顺序填写对应列号。按分析模式选用对应字段。

~~~ini
[TEST]
tbv_col_single = 7
tbv_col_multi = 7,8
~~~

### 数据缺失规则与输出文件

表型缺失标记支持 `NA`、`N/A`、`NaN`、`None`、`null`、句点、`-999`、`-9999`、`-99999` 和空字段。系谱中父母 ID 为 `0`、`0.0` 或 `-999` 时表示未知。

`--out results/run1` 会生成以 `results/run1_` 开头的结果文件，并建立 `results/run1_diagnostics/` 诊断目录。预测会输出 EBV、适用的固定效应和额外随机效应解，以及诊断日志。近交工具输出 `*_inbreeding_coefficients.csv`，`--makeG` 输出 `*_G_matrix.csv`。IF-MME 使用已知方差预测，方差组分估计由 IF-REML 完成。

## 示例数据、运行命令与输出

[examples/](examples/) 提供用于双性状 ABLUP 的虚构系谱和表型数据。示例中有 60 个体，其中 56 个个体各有 3 条重复记录。模型包含群别（Herd）固定效应和永久环境（PE）。IF-REML 估计协方差组分，IF-MME 使用这些组分预测 EBV。

请将 examples/ 放在解压后的 bin/ 目录旁。以下命令把新结果写入 rerun/，保留随包提供的示例结果供对照。

Linux 或 WSL

~~~bash
cd examples
../bin/ifreml --pheno inputs/phenotype.tsv --pedigree inputs/pedigree.tsv \
  --trait 3 4 --fix 2 --random 1 --threads 1 --out rerun/reml/fit
../bin/ifmme --ini prediction.ini --out rerun/mme/pred
~~~

Windows PowerShell

~~~powershell
Set-Location .\examples
..\bin\ifreml.exe --pheno inputs/phenotype.tsv --pedigree inputs/pedigree.tsv --trait 3 4 --fix 2 --random 1 --threads 1 --out rerun/reml/fit
..\bin\ifmme.exe --ini prediction.ini --out rerun/mme/pred
~~~

### 输出文件

例如，--out results/reml/fit 会在 results/reml/ 中写出以 fit_ 开头的文件。--out results/mme/pred 会在 results/mme/ 中写出以 pred_ 开头的文件。关系模型和性状数体现在解表的文件名中。示例目录包含生成的 CSV 以及日志节选。

| 输出 | 内容 | 示例 |
| --- | --- | --- |
| *_ebv_solutions_*.csv | 个体 ID、各性状的 EBV 和适用的表型记录残差。单性状表还包含观测值和拟合值。 | [REML EBV](examples/results/reml/fit_ebv_solutions_ABLUP_multi.csv) · [MME EBV](examples/results/mme/pred_ebv_solutions_ABLUP_multi.csv) |
| *_fixed_effects_solutions_*.csv | 截距、固定效应和协变量解。在多性状示例中，Trait 是性状，Effect 是效应项，Level 是类别，Solution 是对应系数。 | [REML 固定效应](examples/results/reml/fit_fixed_effects_solutions_ABLUP_multi.csv) · [MME 固定效应](examples/results/mme/pred_fixed_effects_solutions_ABLUP_multi.csv) |
| *_random_effects_solutions_*.csv | 模型中额外随机效应的解。Effect 是随机效应块名称，Level 是效应水平，Solution_<trait> 是对应性状的解。 | [REML PE](examples/results/reml/fit_random_effects_solutions_ABLUP_multi.csv) · [MME PE](examples/results/mme/pred_random_effects_solutions_ABLUP_multi.csv) |
| *_variance_components.csv | IF-REML 估计的动物、残差及已拟合额外随机效应协方差组分。IF-MME 输入已知组分，不生成此估计文件。 | [方差组分](examples/results/reml/fit_variance_components.csv) |
| *_ifreml_diagnostic.log 和 *_ifreml_inner_solver.log | REML 外层拟合过程和内层线性求解记录。 | [REML 拟合日志节选](examples/results/reml/fit_ifreml_diagnostic_excerpt.txt) · [REML 求解日志节选](examples/results/reml/fit_ifreml_inner_solver_excerpt.txt) |
| *_ifblup_diagnostic.log | IF-MME 输入、求解状态和输出记录。 | [MME 日志节选](examples/results/mme/pred_ifblup_diagnostic_excerpt.txt) |
| *_diagnostics/ | 诊断摘要。例如多性状 REML 的遗传参数、相关性和迭代历史。 | [遗传参数](examples/results/reml/fit_diagnostics/genetic_parameters_multi_ifreml.csv) · [相关性](examples/results/reml/fit_diagnostics/correlations_multi_ifreml.csv) · [迭代历史](examples/results/reml/fit_diagnostics/aireml_iteration_history_multi.csv) |

相同模型和性状下，IF-REML 与 IF-MME 输出使用相同的 EBV 表结构。以下为个体 AN005 的结果节选，每条记录各占一行。该个体在 3 条记录中的 EBV 相同，而残差对应各记录的观测值减拟合值。

~~~csv
ID,EBV_t1,EBV_t2,residual_t1,residual_t2
AN005,-1.00068783,0.17101904,0.86144505,-0.02778198
AN005,-1.00068783,0.17101904,-0.14327032,-0.70209102
AN005,-1.00068783,0.17101904,-0.26171968,-0.53753998
~~~

在固定效应表中，`t1` 的 `Herd` 效应以 `H1` 为基准，`H2` 相对 `H1` 的估计系数约为 `0.2546`。随机效应表中，`AN005` 的 `t1` 永久环境效应解约为 `0.0583`，它参与该个体各次记录的拟合值。

协方差文件中的性状位置编号从 **0** 开始。本示例中，`0` 对应 `t1`，`1` 对应 `t2`。每个对称矩阵只保存下三角。两个位置相同表示方差，位置不同表示协方差。

~~~csv
block,trait_i,trait_j,covariance
animal,0,0,1.2803362854
animal,1,0,0.0754532130
animal,1,1,0.2773101406
~~~

将动物协方差块用于 IF-MME 的 G0 时，需要把 0.0754532130 填入矩阵的两个非对角位置。残差协方差块 R0 和 random_covariances 中的 PE 块也按同样方法还原为完整对称矩阵。遗传参数 CSV 汇总表型方差、遗传力和重复力等指标。相关性 CSV 按效应和性状组合列出协方差及相关系数。

### 查看日志

| 日志章节 | 内容 |
| --- | --- |
| REML **RUN CONFIGURATION**、**DATA AUDIT**、**MODEL SPECIFICATION** | 本次分析请求、读入的记录数、个体与性状数量，以及模型效应设置。 |
| REML **RELATIONSHIP CONSTRUCTION**、**REML AND SOLVER CONFIGURATION** | 关系矩阵输入和构建过程、估计方法、迹路线及求解设置。 |
| REML **OUTER ITERATIONS** | 组分参数、得分及其不确定性、随机迹探针数、求解工作量、相对残差和每轮耗时。NA 表示该字段不适用于本次路线或没有可用值。 |
| REML **CONVERGENCE**、**FINAL ESTIMATES**、**OUTPUTS AND RESOURCES** | 停止原因和收敛状态、估计组分、输出路径与耗时资源。RunStatus=completed 表示计算任务已完成，GeneralConverged 表示点估计是否收敛，StrictConverged 表示是否达到严格 REML 收敛标准。 |
| REML 内层求解日志 | REML 和最终解中求解的线性系统、求解路线及求解质量。 |
| MME **PARAMETER CARD**、**INPUT DATA AND ALIGNMENT**、**MODEL SPECIFICATION** | 使用的参数卡、个体匹配结果及混合模型效应。 |
| MME **SOLVER ROUTE AND PRECONDITIONER**、**LINEAR SOLVE**、**SOLUTION AND VALIDATION** | 所用求解器、迭代次数、残差阈值和实测残差，以及 SolveStatus。 |
| MME **OUTPUTS AND RESOURCES**、**RUN COMPLETION** | 已写出的结果、资源信息和运行状态。 |
