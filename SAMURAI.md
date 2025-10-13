# SAMURAI

### **Spline Analysis at Mesoscale Utilizing Radar and Aircraft Instrumentation**

SAMURAI is a variational analysis technique developed based primarily on
the work of Ooyama (1987), Ooyama (2002) and Gao et al. (2004). The
SAMURAI analysis yields a maximum likelihood estimate of the atmospheric
state for a given set of observations and error estimates by minimizing
a variational cost function.

The technique has several advantages over traditional objective analysis
techniques, including:

- observational error specifications for different instrumentation
- more complex observation operators for remote sensing data
- the addition of balance constraints such as mass continuity
- including a priori background estimates of the atmospheric state when
  available.

A distinguishing characteristic of the SAMURAI technique compared to
other variational solvers is that the analysis can be performed directly
in an axisymmetric cylindrical coordinate system or in a 3D Cartesian
coordinate system. The two-dimensional solver improves the computational
efficiency and minimizes potential errors in mass conservation that
arise when interpolating from a three-dimensional domain.

Another distinguishing characteristic from other variational solvers is
the use of a Galerkin approach, which is similar to the Fourier spectral
transform but uses the cubic B-spline as a basis Ooyama (2002). The
disadvantage of the B-spline basis is that it is not orthogonal and
therefore requires an extra matrix to obtain the spline coefficients,
but this is a fair trade-off with its other desirable characteristics.
The basis is computationally efficient and continuously differentiable
to second order, allowing for efficient, accurate interpolation to
observation locations, flexible incorporation of boundary conditions,
and high numerical accuracy of kinematic derivatives.

The analysis is performed in a manner similar to the spectral transform
method Machenhauer (1979), transforming to and from the spline
coefficients and physical space at each step of the cost function
minimization.

A more technical description of SAMURAI is given in the appendix of Bell
et al. (2012).

Please reference Bell et al. (2012) if you use SAMURAI in your research.
A description of the 3D version including analytic tests is currently in
preparation, and will serve as a useful citation for v1.x shortly.

### **Contributing to SAMURAI**

- Check out the latest [GitHub
  release](https://github.com/mmbell/samurai) to make sure the feature
  hasn’t been implemented or the bug hasn’t been fixed yet
- Check out the [issue tracker](http://github.com/mmbell/samurai/issues)
  to make sure someone already hasn’t requested it and/or contributed it
- Fork the project
- Start a feature/bugfix branch
- Commit and push until you are happy with your contribution, then open
  a Pull Request.
- Make sure to add tests for the feature/bugfix. This is important so I
  don’t break it in a future version unintentionally.

### **Copyright**

Copyright (c) 2012 Michael Bell

This program is free software: you can redistribute it and/or modify it
under the terms of the GNU General Public License as published by the
Free Software Foundation, either version 3 of the License, or (at your
option) any later version.

This program is distributed in the hope that it will be useful, but
WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General
Public License for more details.

See LICENSE for a copy of the GNU General Public License, or
[gnu.org](http://www.gnu.org/licenses/).

### **References**

Bell, M. M., M. T. Montgomery, and K. A. Emanuel, 2012: Air-sea enthalpy
and momentum exchange at major hurricane wind speeds observed during
CBLAST. *J. Atmos. Sci.*, 69, 3197–3222,
[<doi:10.1175/JAS-D-11-0276.1>](https://doi.org/10.1175/JAS-D-11-0276.1).

Cha, T., and M. M. Bell, 2023: Three-Dimensional Variational
Multi-Doppler Wind Retrieval over Complex Terrain. *J. Atmos. Oceanic
Technol.*, 40, 1381–1405,
[<doi:10.1175/JTECH-D-23-0019.1>](https://doi.org/10.1175/JTECH-D-23-0019.1).

Dennis J. M., A. H. Baker, B. Dobbins, M. M. Bell, J. Sun, Y. Kim, T.-Y.
Cha, 2022: Enabling efficient execution of a variational data
assimilation application. *International Journal of High Performance
Computing Applications*,
[<doi:10.1177/10943420221119801>](https://doi.org/0.1177/10943420221119801).

Foerster, A., and M. M. Bell, 2017: Thermodynamic Retrieval in Rapidly
Rotating Vortices from Multiple-Doppler Radar. *J. Atmospheric Ocean.
Technol.*, 34, 2353-2374,
[<doi:10.1175/JTECH-D-17-0073.1>](https://doi.org/10.1175/JTECH-D-17-0073.1).

Gao, J., M. Xue, K. Brewster, and K. K. Droegemeier, 2004: A
three-dimensional variational data analysis method with recursive filter
for Doppler radars. *J. Atmos. Oceanic Technol.*, **21**, 457–469.

Machenhauer, B., 1979: The spectral method. *Numerical methods used in
atmospheric models*, A. Kasahara, Ed., GARP Publications Series No 17,
WMO and ICSU, Vol. 2, pp. 121–275.

Ooyama, K. V., 1987: Scale controlled objective analysis. *Mon. Wea.
Rev.*, **115**, 2479–2506.

Ooyama, K. V., 2002: The cubic-spline transform method: Basic
definitions and tests in a 1d single domain. *Mon. Wea. Rev.*, **130**,
2392–2415.

### **Installation**

SAMURAI is available to install through GitHub. In most cases, users
should install SAMURAI from the main [LROSE
repository](https://github.com/NCAR/lrose-core/releases). Instructions
on how to install via
[Homebrew](https://github.com/NCAR/lrose-core/blob/master/docs/download/install_using_homebrew.mac_osx.md)
and
[Cmake](https://github.com/NCAR/lrose-core/blob/master/docs/build/build_samurai.md)
are available on the LROSE repository.

Some advanced users may want intermediate updates to SAMURAI in between
the lower-frequency LROSE releases. SAMURAI is also available through
its own [repository](https://github.com/mmbell/samurai), which has its
own compilation
[instructions](https://github.com/mmbell/samurai?tab=readme-ov-file#compilation).

### **Running SAMURAI**

The `samurai` binary takes a single argument in the form of a TDRP
parameter file describing the analysis. Observational data and reference
frame information (i.e., the center file) should be placed in an input
subdirectory that is specified in the parameter file.

To check all command line options for SAMURAI, including debugging
options and file paths, the typical ‘-h’ flag can be invoked:

`samurai -h`

Likewise, to print a listing of the default parameter file contents, use
the following command:

`samurai -print_params`

To create a copy of the default parameter file for use and editing, use
the above command followed by the right-pointing angle bracket (i.e.,
greater-than symbol), and a name of your choosing:

`samurai -print_params > samurai.params`

To run samurai, use the following command:

`samurai -params ./samurai.params`

The current interface is available for 3D Cartesian and 3D cylindrical
analysis. The 2D Cylindrical interface will be added soon.

Several utility scripts are included in the
[util](https://github.com/mmbell/samurai/tree/main/util) subdirectory,
and more will be added as available.

Example XML files for Cartesian and cylindrical analyses are included in
the [bin](https://github.com/mmbell/samurai/tree/main/bin) subdirectory
and are described below. These will be converted to TDRP parameter files
soon.

#### **Input Directory**

To run, SAMURAI looks for data, a center file, and an optional
background file in the input subdirectory specified in the parameter
file.

##### **Center File**

The only requirement for doing an analysis is a frame-of-reference file,
also referred to as the center file, in the input directory. This file
contains 1 second positions of a lat/lon reference point for the domain,
and the motion of the frame. For tropical cyclone (TC) analyses this is
usually the center of circulation, but can be any arbitrary reference
point. The filename is *YYYYMMDD.cen* where the date refers to the first
line of the file. The file structure consists of the following columns:

| \#1        | \#2      | \#3       | \#4     | \#5     |
|------------|----------|-----------|---------|---------|
| Time (UTC) | Latitude | Longitude | V-speed | U-speed |
| HHMMSS     | degrees  | degrees   | m/s     | m/s     |

Center File Columns

Times are in UTC, and exceed 240000 when crossing over to the following
day. *Note that V and U follow latitude and longitude (not U then V)*.
Only data that falls between the first time to last time in the file
will be used in the analysis, so this file sets both the time limits and
analysis location. A simple linear track can be generated using the
supplied `samurai_lineartrack.pl` script in the
[util](https://github.com/mmbell/samurai/tree/main/util) directory.

##### **Background File**

If a background state is used, the software looks for a file called
`samurai_Background.in`. This is a text file consisting of kinematic and
thermodynamic data for an *a priori* estimate of the atmosphere.
Numerical model analyses, idealized states, or other estimates can be
used in this file. The file format consists of the following variables
in 1-D arrays:

| \#1 | \#2 | \#3 | \#4 | \#5 | \#6 | \#7 | \#8 | \#9 | \#10 | \#11 | \#12 |
|----|----|----|----|----|----|----|----|----|----|----|----|
| Time (UTC) | Latitude | Longitude | Altitude | U | V | W | Temperature | Qv | Dry air density | Qr or dBZ | Terrain height |
| YYYY-MM-DD_hh:mm:ss | degrees | degrees | m | m/s | m/s | m/s | K | g/kg | kg/m^3 | g/kg or dBZ | m |

Background File Columns

The time has to be in the limits specified by the frame-of-reference
file, and the data should extend beyond the analysis domain boundaries.
U and V wind speeds are earth relative. The data do not have to be
evenly spaced, but the ordering of the positions is important. Data
should be sorted by altitude, such that each successive column of data
is appended with altitude increasing. Data from the background file are
objectively analyzed and then transformed to spline coefficients. If
greater fidelity and mass-conservation of the background is desired, the
background state can be “adjusted” to closely match the
pseudo-observations given in the file and mass-balanced.

An example of a background file is shown below. Note how the data are
sorted by altitude in column \#4.

<figure>
<img src="../../blob/master/images/wiki_files/Samurai_background_file_ex.png"
title="Samurai_background_file_ex.png" width="600" />
<figcaption>Samurai_background_file_ex.png</figcaption>
</figure>

##### **Data Formats**

SAMURAI can read several text data formats commonly used for aircraft
observations. All data files in the `data_directory` will be included in
the analysis. The read subroutine for each datatype is determined by the
file suffix.

- frd = Dropsonde format used by HRD
- cls = Dropsonde format used by older versions of ASPEN
- sec = 1 second flight level data format used by HRD
- ten = 10 second flight level data format used by USAF
- swp = Doppler radar format used by NCAR/EOL
- sfmr = Custom format for SFMR data
- Wwind = Dropsonde format used by some versions of ASPEN (modified
  CLASS)
- eol = Dropsonde format used by most recent version of ASPEN (modified
  CLASS)
- qscat = Custom format for QUIKSCAT data
- ascat = Custom format for ASCAT data
- nopp = Custom format for NOPP scatterometer products
- cimss = Atmospheric motion vector format used by CIMSS/Wisconsin
- dwl = Doppler lidar format used by Simpsons Weather Associates
- insitu = Custom format for insitu observations

Native formats should work without too much trouble. Please refer to the
VarDriver.cpp code for details on the custom formats. Instrument errors
are configurable in the XML configuration, but are currently limited to
fixed errors per instrument except for Doppler radar.

#### **Parameter File and SAMURAI Configuration**

The parameter file is either in the LROSE TDRP or an XML format that
allows the user to customize the analysis. Details on the specific
options are given below.

##### **Grid Definition**

These options define the analysis grid.

<span style="color: #666666;">i_min, i_max, i_incr, j_min, j_max, j_incr, k_min, k_max, k_incr </span>
The minimum and maximum horizontal distances are relative to the moving
frame-of-reference. The vertical distance is relative to the surface.
Topography is not currently supported, but will be in a future release.
All distances are in kilometers, and the number of gridpoints is
calculated from the given parameters. For the RTZ mode, the j dimension
is in degrees. For periodic boundary conditions, the min and max should
be the points where the domain matches (e.g. 0 and 360).

##### **Operation**

These options determine how the program runs.

<span style="color: #666666;">mode</span>
The mode of operation. Two modes are currently supported. The “XYZ”
option performs a 3D Cartesian analysis. The “RTZ” option performs a 3D
cylindrical analysis. A 2D cylindrical mode is available in the code,
but is not currently exposed to the interface. An axisymmetric version
of the 3D cylindrical analysis mode will be available later in the 1.x
series.

<!-- -->

<span style="color: #666666;">load_background</span>
If this option is set to ‘true’ then the `samurai_Background.in` file
will be loaded and objectively analyzed.

<!-- -->

<span style="color: #666666;">adjust_background </span>
If this option is set to ‘true’ then a variational analysis will be
conducted using the pseudo-observations. The analysis parameters will be
set to those from iteration 1 below.

<!-- -->

<span style="color: #666666;">preprocess_obs </span>
If this option is set to ‘true’ then the raw data files will be
preprocessed according to their file suffixes. The output of the
preprocessor is a text file called `samurai_Observations.in`. If this
option is set to ‘false’ then the program will load the observations
directly from the Observations.in file, located in the `data_directory`.
Setting this to ‘false’ is useful for synthetic observations, but is not
recommended for restarts at the current time.

<!-- -->

<span style="color: #666666;">num_iterations </span>
Multiple iterations of the analysis can be performed by incrementing
this number. The parameters for each iteration can change, which is
useful for multi-pass (i.e. coarse to fine) analyses. The analysis from
the previous iteration is used as the background for the next iteration.

<!-- -->

<span style="color: #666666;">output_mish </span>
The analysis is performed computationally on a Gaussian quadrature
“mish” that is finer resolution than the analysis grid defined above.
Normally you just want the nodal values, but you can also output the
mish values if you like. This would be useful if you are planning to
integrate any of the quantities. The mish values are only output to the
text file, not to the NetCDF or Asi files.

<!-- -->

<span style="color: #666666;">output_txt </span>
The data can be output in a tab-delimited text file for easy ingest into
Matlab or other analysis software. Columns are labeled with the variable
names, but see the NetCDF output for units and long names. The output
file name is samurai_<mode>_analysis.out
(e.g. samurai_XYZ_analysis.out).

<!-- -->

<span style="color: #666666;">output_qc </span>
A summary text file of all the observations and their weights that went
into the analysis can be output. This file is useful for comparing the
analysis versus the observations. The output file name is
samurai_QC_analysis.out

<!-- -->

<span style="color: #666666;">output_netcdf </span>
The most compact and complete output format is NetCDF. Metadata follows
the COARDS conventions for use with GRaDs. The output file name is
samurai_<mode>_analysis.nc

<!-- -->

<span style="color: #666666;">output_asi </span>
This output format is an ASCII representation of the CEDRIC data format
used in radar analysis. It can be used with the
[grid2ps](https://github.com/mmbell/grid2ps) graphics package.

##### **Background**

These options set information about the background state.

<span style="color: #666666;">ref_state </span>
This is a filename containing parameters that define the hydrostatic
reference state used in the analysis. The default is the Dunion (2011)
moist tropical sounding (dunion_mt.snd) which will be used if the
specified sounding file cannot be found. The sounding must be given in
terms of a surface pressure value in hPa, and 4th order polynomial
curvefit coefficients for vertical profiles of qv, dry air density, and
vertical pressure gradient. Note that qv is given in terms of a biased
hyperbolic transform, which is approximately 0.5\*qv for values above
10^-7 g/kg. The pressure gradient is in Pa/m. Temperature is calculated
from the other quantities. The 4th order fit allows for easy
differentiation and integration to ensure hydrostatic balance and
accurate vertical derivatives. The drawback is that complex reference
states are not possible. Since the main purpose of the reference state
is to remove strong vertical gradients from the analysis, not
necessarily provide a perfectly realistic sounding for numerical weather
prediction, the 4th order representation is believed sufficient.
Different (better?) sounding specifications may be available in a later
release as requested.

<!-- -->

<span style="color: #666666;">ref_time </span>
This defines the reference time HH:MM:SS when outputting to netCDF. This
time needs to be within the defined frame-of-reference time limits, and
will be used to convert the Cartesian analysis to lat/lon in the netCDF
file.

<!-- -->

<span style="color: #666666;">i_background_roi, j_background_roi </span>
The background radius of influence in km, or degrees in j dimension of
RTZ mode. This sets the radius of influence for the exponential
weighting function used to objectively analyze the background estimates.
The ROI should be set to approximately the resolution of your background
field, or slightly longer for a smoother background. The exponential
weighting function is given by exp(-2.302585092994045\*r<sup>2/R</sup>2)
where r is the distance from the background estimate to the mish
location, and R is the magnitude of the radius of influence vector. The
multiplier is used such that the weight drops to 0.1 for one node
increment, and 0.01 for two node increments.

<!-- -->


The vertical interpolation is performed by cubic B-splines in a
logarithmic height coordinate. This allows for better interpolation from
pressure or sigma coordinate background fields and maintains high
resolution in the vertical.

<!-- -->


“Adjustment” of the background field is recommended for large departures
from the original background geometry to the regular SAMURAI height
grid.

##### **Radar**

These options set radar analysis parameters.

<span style="color: #666666;">radar_skip </span>
This option can be used to skip beams in the radar data. When set to
‘1’, all beams are used. This is primarily used to thin the data to
decrease the computational burden when using a lot of radar data.

<!-- -->

<span style="color: #666666;">radar_stride </span>
This option sets the number of gates over which averaging occurs along
the beam. A stride of ‘1’ uses all data, and higher numbers average
multiple gates of the given stride. This is used to thin the data for
computational reasons, to reduce noise, or to reduce the spatial scale
of the radar observations.

<!-- -->

<span style="color: #666666;">dynamic_stride </span>
When set to ‘1’ the stride is dynamically determined based on the range.
At short range, the minimum stride is set to the radarstride value. As
the range increases, the stride increases to try and approximate
spherical pulse volumes.

<!-- -->

<span style="color: #666666;">qr_variable </span>
In the default ‘dbz’ mode, the reflectivity is objectively analyzed and
not included in the cost function. If this is set to ‘qr’, then
reflectivity is converted to liquid water using Z-M relationships
defined in Gamache et al. (1993) and used as an additional variable in
the cost function minimization. This could be used to combine
reflectivity with other liquid water measurements, but does increase the
computation time.

<!-- -->

<span style="color: #666666;">i_reflectivity_roi, j_reflectivity_roi, k_reflectivity_roi </span>
The reflectivity radius of influence in km, or degrees in j dimension of
RTZ mode. This sets the radius of influence for the exponential
weighting function used to objectively analyze the reflectivity. A
vertical radius of influence is included here, as opposed to the
background ROI, to account for the interpolation from a spherical
coordinate system used in radar scanning as opposed to (generally) from
pressure or sigma coordinates for background fields. See background_roi
description above for details on the exponential weighting function.

<!-- -->

<span style="color: #666666;">dbz_pseudow_weight </span>
Setting this greater than ‘0’ will create pseudo-observations of the
vertical velocity boundary condition based on the reflectivity. A
non-zero value sets a weak constraint for zero vertical velocity at
echo-top and at the surface. The number specifies the pseudo-error in
m/s. Note that larger values set a weaker constraint, and smaller
numbers greater than zero set a stronger constraint. Strong vertical
velocity constraints at the surface and domain top can be set using
boundary conditions, but this is provides a weak constraint at the
surface and a variable height in the middle of the domain.

<!-- -->

<span style="color: #666666;">radar_dbz </span>
The name of the reflectivity field in the radar data.

<!-- -->

<span style="color: #666666;">radar_vel </span>
The name of the Doppler velocity field in the radar data.

<!-- -->

<span style="color: #666666;">radar_sw </span>
The name of the spectrum width field in the radar data.

<!-- -->

<span style="color: #666666;">mask_reflectivity </span>
The analysis can be set to missing data where there is no reflectivity.
If set to ‘None’ then no masking is performed. A numerical value will be
used as a threshold for the masking, with all data at nodes having less
than the given reflectivity value removed.

##### **Parameters**

These parameters set the errors, filtering, and weights for the cost
function for each iteration of the outer loop. The iteration is set via
the “iter” attribute. If the number of iterations is less than “iter”
then the parameter values are ignored.

<span style="color: #666666;">bg_rhou_error, bg_rhov_error, bg_rhow_error, bg_tempk_error, bg_qv_error, bg_rhoa_error, bg_qr_error </span>
The error numbers represent the standard deviation of the background
error for each variable. If no background field is used, these should be
set relatively high.

<!-- -->

<span style="color: #666666;">mc_weight </span>
This number specifies the weight given to the mass continuity
constraint. Mass continuity is enforced by pseudo-observations of the
momentum gradients at the spline nodes. Larger numbers indicate a
stronger constraint, zero means no constraint.

<!-- -->

<span style="color: #666666;">i_filter_length, j_filter_length, k_filter_length </span>
These numbers set the Gaussian recursive filter length scale in
gridpoints. If set to ‘-1’, the recursive filter is turned off for the
given dimension. The minimum recommended value is 2.0, with higher
values corresponding to larger spatial influence of the observations.
Higher values also result in a smoother analysis. A journal article and
Wiki page describing the available filters in SAMURAI are in
preparation.

<!-- -->

<span style="color: #666666;">i_spline_cutoff, j_spline_cutoff, k_spline_cutoff </span>
These numbers set the spline cutoff length scale in gridpoints. See
Ooyama (2002) for a discussion of the spline cutoff length. The
recommended value is 2.0.

<!-- -->

<span style="color: #666666;">i_max_wavenumber, j_max_wavenumber, k_max_wavenumber</span>
These numbers act as a direct filter in frequency space. They are
currently NOT implemented, but are included as placeholder for future
1.x versions.

##### **Boundary Conditions**

Homogeneous spline boundary conditions can be enforced in either or both
the horizontal and vertical. Available options are R0, R1T0, R1T1, R1T2,
R2T10, R2T20, R3, and PERIODIC following Ooyama (2002). The default
“non”-boundary condition (R0) adds a buffer set of gridpoints that are
used to calculate the solution but are discarded for output. Different
boundary conditions can be set on the left (L) or right (R) side of the
domain for each variable and dimension. The most common option other
than R0 would be R1T0 for vertical velocity (rhow = 0) at the surface
and/or domain top. Periodic domains are only valid for the i and j
dimension, but are available in both the XYZ and RTZ mode. R1T10 and
non-homogeneous boundary conditions should be available in a future
release.

##### **Observation Errors**

Errors for a variety of standard instrumentation are included in the
example configurations. Note that the specified error is given in terms
of a standard deviation, and includes both instrument and representation
error. Errors are fixed for all observations from a particular
instrument except radar. In the radar case, the spectrum width and
elevation angle are used to define the error for each radar gate. A
minimum error (radar_min_error) is also enforced.

##### **Option**

This group is reserved for future options that are not mandatory. Users
wishing to implement new options are encouraged to add them here for
inclusion in a future release.

<span style="color: #666666;">spline_approximation </span>
The cubic B-spline used in the analysis requires several mathematical
evaluations to compute, and is called many times during an analysis. To
reduce computation time, the spline can be approximated by a
pre-calculated look-up table with ~1e-12 or ~1e-6 precision. A value of
‘0’ here uses the full, unapproximated spline calculation, with ‘1’ or
‘2’ increasing the approximation and decreasing the precision. Tests
suggest that the results are minimally changed with the ‘2’
approximation, but computation time can be decreased significantly.