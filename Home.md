## **LROSE: The Lidar Radar Open Software Environment**

### **Overview**

<figure>
  <img align=right width="200" alt="Rosa Laguna 2022-07-06 6687" src="./files/Laguna_rose.jpg"/> 
</figure>

<!--- ADD CAPTION!!!
Salicyna, CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0, via Wikimedia Commons.
-->

The current LROSE release is called **“Laguna”** (a versatile climbing rose, [image source](https://commons.wikimedia.org/wiki/File:Rosa_Laguna_2022-07-06_6687.jpg)) and encompasses six key toolsets that define a core lidar/radar workflow: *[Convert](#convert), [Display](#display), [QC](#quality-control), [Grid](#grid), [Echo](#echo), and [Winds](#wind).* **Laguna** focuses on high-quality, well-tested, well-maintained and well-documented key applications as ‘building blocks’, allowing users to assemble trusted, reproducible workflows to accomplish more complex scientific tasks. 

Some highlights for Laguna:

- The cmake build option now supports qt6.
- Packages are available for Centos, Ubuntu, Fedora 37, 38, 39, Alma
  Linux, Suse.
- Bug fixes and updates to Radx applications.
- HawkEdit is now a beta version, and has undergone considerable testing
  from users.

Laguna can be compiled in C++ for native apps on Linux or Mac.
Preliminary support is available for some tools on Windows.

We encourage users to [register](https://docs.google.com/forms/d/e/1FAIpQLScx_X7RUPuRC4PPA3kGD3ismFptOBwWKeTabRsBLGy9h5f3Nw/viewform?usp=dialog) in
order to receive critical software updates, and sign up for the mailing
list to help build the LROSE community.

[Help](http://lrose.net/help.html) can be obtained by posting issues
directly to the [lrose-core](https://github.com/NCAR/lrose-core) GitHub
repository, via our help mailing list, or [Discourse user forum](http://forum.lrose.net/). 
For detailed instructions on what to include when submitting an issue on the 
[lrose-core](https://github.com/NCAR/lrose-core) GitHub repository, please follow [this guide](https://github.com/NCAR/lrose-docs/blob/master/CONTRIBUTING.md).

LROSE is a co-operative project between:

- [Dept. of Atmospheric Science at Colorado State University
  (CSU)](http://www.atmos.colostate.edu/) and the
- [The Earth Observing Lab at the National Center for Atmospheric
  Research
  (NCAR)](https://www.eol.ucar.edu/content/lidar-radar-open-software-environment).

LROSE is funded by the [National Science
Foundation](https://www.nsf.gov).

### **Citations for LROSE tools**

Please cite the version of LROSE tools you use for publication. If you
are unsure of the version, please cite the latest stable release.

- **[lrose-laguna, 2025](https://doi.org/10.5281/zenodo.16920659)**: DeHart, J., Dixon, M., Javornik, B., Bell, M., Cha, T.-Y., DesRosiers, A., & Lee, W.-C. (2025). nsf-lrose/lrose-releases: lrose-core-20250811 (lrose-core-20250811). Zenodo. https://doi.org/10.5281/zenodo.16920659
- **[lrose-colette, 2025](https://doi.org/10.5281/zenodo.14624762)**:
  DeHart, J., Dixon, M., Javornik, B., Bell, M., Cha, T.-Y., DesRosiers,
  A., & Lee, W.-C. (2025). nsf-lrose/lrose-releases:
  lrose-colette-20250105 (lrose-colette-20250105). Zenodo.
  <https://doi.org/10.5281/zenodo.14624762>
- **[lrose-jade, 2023](https://doi.org/10.5281/zenodo.11479603)**:
  DeHart, J., Dixon, M., Javornik, B., Bell, M., Cha, T.-Y., DesRosiers,
  A., & Lee, W.-C. (2024). nsf-lrose/lrose-releases: lrose-jade-20230814
  (lrose-jade-20230814). Zenodo.
  <https://doi.org/10.5281/zenodo.11479603>
- **[lrose-topaz, 2022](https://doi.org/10.5281/zenodo.6909479)**:
  Michael M. Bell. (2022). nsf-lrose/lrose-topaz: lrose-topaz-20220222
  (lrose-topaz-20220222). Zenodo.
  <https://doi.org/10.5281/zenodo.6909479>
- **[lrose-elle, 2021](https://doi.org/10.5281/zenodo.5523312)**:
  Michael M. Bell, Michael Dixon, Wen-Chau Lee, Brenda Javornik,
  Jennifer DeHart, & Ting-Yu Cha. (2021). nsf-lrose/lrose-elle:
  lrose-elle stable final release 20210312 (lrose-elle-20210312).
  Zenodo. <https://doi.org/10.5281/zenodo.5523312>
- **[lrose-cyclone, 2020](https://doi.org/10.5281/zenodo.3604387)**:
  Michael M. Bell, & Bruno Melli. (2020). nsf-lrose/lrose-cyclone:
  lrose-cyclone release 20200110 (lrose-cyclone-20200110). Zenodo.
  <https://doi.org/10.5281/zenodo.3604387>
- **[lrose-blaze, 2019](https://doi.org/10.5281/zenodo.2532758)**:
  Michael M. Bell. (2019). nsf-lrose/lrose-blaze: lrose-blaze-20190105
  (lrose-blaze-20190105). Zenodo.
  <https://doi.org/10.5281/zenodo.2532758>

### **Installation Instructions**

- **Homebrew Installation**
  - **[Mac Homebrew
    installation](https://github.com/NCAR/lrose-core/blob/master/docs/download/install_using_homebrew.mac_osx.md)** -
    For Native applications on the Mac, the recommended method is to use
    Homebrew. The formula contains all the necessary dependencies and
    builds instructions.

<!-- -->

- **Source Installation** - Intended for users who wish to do a manual
  build or build in a non-standard location. Source compilation is best
  performed using a supplied Python script.
  - **[Build
    system](https://github.com/NCAR/lrose-core/blob/master/docs/build/LROSE_build_main_page.md)** -
    For LINUX and MAC OS cmake/autoconf/manual builds and code
    development

<!-- -->

- **Windows Installation** - LROSE can be installed on Windows machines using the Linux subsystem.
  - **[Windows installation](https://github.com/NCAR/lrose-core/blob/master/docs/build/LROSE-Windows-Installation-Help.pdf)** -
    For Windows installation.

<!-- -->

- **CIDD Binary Installation**
  - **[CIDD Binary
    Release](https://github.com/NCAR/lrose-core/blob/master/docs/download/CIDD_binary_download_and_install.linux.md)** -
    CIDD depends on a 32-bit build, which complicates the build and
    install for the core. The CIDD display application is not included
    in the standard lrose-core packages (above).

#### Verify the Installation

A quick way to verify that the LROSE software installed properly is to
run the application with the `-h` flag, as shown in the commands below.
These commands should provide a list of command line options. There
should be no errors associated with running these commands.

If installing through Homebrew or other packages, LROSE applications
should be added to your path, such that the application can be called
with just its name, as shown below.

- `RadxPrint -h`

If the above command does not work and `which RadxPrint` returns
nothing, use the following command or replace the path with the path
into which LROSE was installed.

- `/usr/local/bin/RadxPrint -h`

Other commands to use to test the installation include:

- `RadxConvert -h`

<!-- -->

- `Radx2Grid -h`

<!-- -->

- `HawkEye`

### **LROSE Science Gateway and Tutorials**

We are in the process of transitioning most of our tutorials to our new
LROSE Science Gateway hosted on JupyterHub servers deployed on NSF's
Jetstream2 supercomputer at Indiana University. The notebooks can also
be found on our [GitHub](https://github.com/nsf-lrose/lrose-hub)
repository. This work is supported by NSF award AGS-2103776. For more
information, please contact the LROSE team directly for JupyterHub
access or setting up a classroom exercise or workshop.

#### Quick Start Tutorial

The tutorial below provides an introductory guide to using LROSE. A sample NEXRAD data file is provided and tasks include printing metadata, format conversion to CfRadial, opening the
data in HawkEye, regridding the data from a polar to Cartesian grid, and
saving a parameter file.

- **[LROSE Quickstart
  Tutorial](Lrose_quickstart)**

Our old tutorials can be found
[here](Old_lrose_tutorials).

### **Toolsets**

In the current release, the following tools are available:

#### Convert

- **[RadxPrint](RadxPrint)** - Query
  files to determine properties and support by the Radx engine
- **[RadxConvert](RadxConvert)** -
  Convert 24 different lidar and radar formats to CfRadial NetCDF format
- **[RadxBufr](RadxBufr)** - Convert
  Bufr format to CfRadial NetCDF format

#### Display

- **[HawkEye](HawkEye)** - Real-time and
  archive display suitable for both scanning and vertically pointing
  radars.

#### Quality Control

- **[RadxDiffFields](RadxDiffFields)** -
  Compare two fields in different CfRadial files
- **[RadxDiffVol](RadxDiffVol)** -
  Compare two volumes in different CfRadial files
- **[RadxMergeFields](RadxMergeFields)** -
  Merge fields from different CfRadial files
- **[RadxFilter](RadxFilter)** - Perform
  simple filtering operations
- **[RadxClutter](RadxClutter)** -
  Create a mask for persistent ground clutter
- **[RadxDealias](RadxDealias)** -
  Dealias single-Doppler data
- **[RadxQc](RadxQc)** - General quality
  control
- **[IntfRemove](IntfRemove)** -
  Identify and remove interference in Titan data
- **[RadxModelQc](RadxModelQc)** -
  Filter Radx data
- **[RadxClutMon](RadxClutMon)** -
  Clutter analysis
- **[TsCalAuto](TsCalAuto)** - Radar
  calibration analysis
- **[RadarCal](RadarCal)** - Analyze
  calibration data
- **[RadxSunMon](RadxSunMon)** - Search
  for sun spikes and perform solar analysis
- **[SunCal](SunCal)** - Analyze time
  series data from sun scans

</details>

#### Grid

- **[Radx2Grid](Radx2Grid)** - Gridding
  and interpolation of ground-based radar data

#### Echo

- **[RadxKdp](RadxKdp)** - KDP and
  Attenuation calculations
- **[RadxPid](RadxPid)** - KDP,
  Attenuation, and Particle Identification
- **[RadxRate](RadxRate)** - KDP,
  Attenuation, PID, and Rain Rate
- **[RadxQpe](RadxQpe)** - Accumulated
  Quantitative Precipitation Estimation
- **[RadxHca](RadxHca)** - NEXRAD
  Hydrometeor Classification Algorithm
- **[RateAccum](RateAccum)** -
  Accumulated Precipitation (*recommended*)
- **[PrecipAccum](PrecipAccum)** -
  Accumulated Precipitation (*not recommended*)
- **[RadxBeamBlock](RadxBeamBlock)** -
  Beam Blockage Estimation
- **[ConvStrat](ConvStrat)** - Identify
  convective and stratiform regions in Cartesian radar volume
- **[RadxMesoCyclone](RadxMesoCyclone)** -
  Identify mesocyclones in radar data
- **[QpeVerify](QpeVerify)** - Compare
  radar-derived and observed precipitation accumulation
- **[RefractCalib](RefractCalib)** -
  Create calibration file used by RefractCompute
- **[RefractCompute](RefractCompute)** -
  Compute refractivity
- **[CalcMoisture](CalcMoisture)** -
  Calculate moisture fields from refractivity
- **[Titan](Titan)** - Thunderstorm
  Identification, Tracking, Analysis, and Nowcasting application
- **[Tracks2Ascii](Tracks2Ascii)** -
  Print out storm and track data in ASCII format
- **[Tstorms2Xml](Tstorms2Xml)** -
  Convert storms data to XML or Spdb
- **[StormInitLocation](StormInitLocation)** -
  Write out the initiation location of significant storms
- **[ScaleSep](ScaleSep)** - Separate a
  radar image into different spatial scales
- **[Colide](Colide)** - Detect and
  extrapolate boundaries
- **[ctrec](ctrec)** - Track echo motion
- **[Rview](Rview)** - Visualize Titan
  data (spatially)
- **[TimeHist](TimeHist)** - Visualize
  Titan data (through time)

#### Wind

- **[RadxEvad](RadxEvad)** - Extended
  Velocity Azimuth Display single-Doppler retrieval
- **[FRACTL](FRACTL)** - Fast Reorder
  and CEDRIC Technique in LROSE multi-Doppler retrieval
- **[SAMURAI](SAMURAI)** - Variational
  multi-Doppler retrieval and analysis package
- **[VORTRAC](VORTRAC)** - Vortex
  Objective Radar Tracking and Circulation single-Doppler retrieval
- **[OpticalFlow](OpticalFlow)** -
  Estimate 2-D velocity of a radar field

## **Practical Radar Meteorology**

The material contained here is designed to supplement radar textbooks
and course materials with scientific background on common procedures
used in radar meteorology. When combined with the above tutorials and
documentation, these practical guides will help apply LROSE tools for
scientific applications.

1.  [Cartesian Gridding of Polar Radar
    Data](Radx2Grid_Gridding_Options)
2.  [Convective/Stratiform
    Partitioning](Radx2Grid_Convective_Stratiform)
3.  [Kdp Calculation](KDP_estimation)
4.  [Rain Rate
    Calculations](RadxRate_equations)
5.  [Attenuation
    Correction](Estimated_Attenuation)
6.  [Particle Identification using Fuzzy
    Logic](RadxPid_fuzzylogic)
7.  [Quantitative Precipitation
    Estimation](RadxQpe_expanded)
8.  [Velocity
    Dealiasing](RadxDealias_James_and_Houze_2001)

## **LROSE Workshops**

### LROSE AMS 2020 Mini Workshop

- **[Meeting
  Notes](./files/LROSE_AMS_2020_Mini-Workshop_Agenda.pdf)**
- **[LROSE Mini-Workshop
  Slides](./files/Mmbell_LROSE_AMSannual2020_small.pdf)**
- **[LROSE Cyclone Multi-Doppler Tutorial
  Slides](./files/LROSE-CycloneDoppler_small.pdf)**
- **[Brief Hawkeye Tutorial
  Slides](./files/HawkEye_Tutorial.pdf)**

### LROSE Fall 2021 Virtual Workshop

- **Meeting Notes**
- **[Pre-recorded
  Videos](2021_Fall_Workshop_Videos)**
- **[Session Recordings and
  Slides](2021_Fall_Workshop_Sessions)**

### LROSE AMS 2023 Workshop

- **[Meeting
  Notes](./files/2023_LROSE_AMS_Workshop_Notes.pdf)**
- **[Session Recordings and
  Slides](2023_AMS_Workshop_Sessions)**

### LROSE AMS 2025 Workshop

- **[Meeting
  Notes](./files/2025_LROSE_AMS_Workshop_Notes.pdf)**
- **[Session Recordings and
  Slides](2025_AMS_Workshop_Sessions)**

### LROSE 2025 Intermediate SAMURAI Workshop

- **[Session Recordings and
  Slides](2025_SAMURAI_Workshop_Sessions)**

### LROSE 2026 Intermediate TITAN Workshop

- **[Session Recordings and
  Slides](2026_TITAN_Workshop_Sessions)**
