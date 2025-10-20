### **LROSE quickstart tutorial**

Follow these steps to get up and running quickly with LROSE, and then
continue through the documentation for more details about LROSE
software.

#### **A Basic LROSE Workflow**

This quick start guide covers a basic LROSE analysis workflow:

1.  Print data header from a NEXRAD file using RadxPrint.

<!-- -->

2.  Convert Level II data to CfRadial format using RadxConvert.

<!-- -->

3.  Display the data in CfRadial format using Hawkeye.

<!-- -->

4.  Perform coordinate transformations from the polar grid to a
    Cartesian grid using Radx2Grid.

<!-- -->

5.  Create a parameter file, which can be edited and used in Radx2Grid.

#### **Install**

Installation instructions for brew, Linux packages, and source can be
found on the [GitHub release
page](https://github.com/NCAR/lrose-core/releases) for each release of
LROSE.

#### **Get some data**

A sample NEXRAD level II file is available
[here](http://lrose.net/downloads/Level2_KAMX_20161006_1906.ar2v) for
use with this quick start guide. If you have your own data, just replace
the filename in all the subsequent examples with your data. Open a
terminal on Mac or Linux, and change the directory to where your data
resides.

`cd /path/to/my/data`

#### **Inspect the data**

LROSE can handle 24 radar and lidar formats (and counting). To see if
your data works with LROSE, first use RadxPrint to print the metadata.

The following instructions assume you are using the LROSE binaries. If
you are using your own data, replace the name of the file. The -f flag
tells LROSE to use the FILELIST mode, where the path to the file is
provided (the wildcard symbol \* can be used to link to multiple files).

`RadxPrint -f $PWD/Level2_KAMX_20161006_1906.ar2v  `

If the program returns ‘File format not recognized’ then it is not a
file format that LROSE currently supports. Otherwise, you should see
text output with all the metadata from your file.

#### **Convert the data to CfRadial**

The LROSE workflow relies on the CfRadial format for all subsequent
display and analysis. Use RadxConvert to convert your file(s) to
CfRadial. It will work on any file that is recognized by RadxPrint from
the first step through the Radx engine backend. Here, the -outdir flag
tells RadxConvert the output directory, or where the output files should
be written.

`RadxConvert -f $PWD/Level2_KAMX_20161006_1906.ar2v -outdir $PWD/output`

#### **Display the data in HawkEye**

HawkEye is a next generation data display that will eventually include
editing capabilities. Use HawkEye to view the CfRadial files generated
by RadxConvert on Linux and Mac (dmg) operating systems, respectively:

`HawkEye -f $PWD/output/20161006/*`
`/Applications/HawkEye.app/Contents/MacOS/HawkEye -f $PWD/output/20161006/*`

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Qs_hawkeye_ref.png" title="Qs_hawkeye_ref.png" width="550"
alt="Qs_hawkeye_ref.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Qs_hawkeye_vel.png" title="Qs_hawkeye_vel.png" width="550"
alt="Qs_hawkeye_vel.png" />

#### **Grid the data into Cartesian space**

A common first step for working with NEXRAD data is to interpolate the
data from its native radial coordinate to a regular grid. Radx2Grid can
grid ground-based and some airborne lidar and radar data in spherical
and Cartesian space. While there are many options for Radx2Grid, a basic
gridding technique can be accomplished simply:

`Radx2Grid -f $PWD/output/20161006/* -outdir $PWD/grid`

#### **Create a parameter file**

All of the aforementioned steps have used the default parameters, which
likely are not be appropriate for each user. Most users will specify
their desired parameters in a parameter file, which is read by the
application. The -print_params flag will write out the parameters, which
can be saved to a text file, as shown below. This parameter file can be
opened by any text editor and edited by the user.

`Radx2Grid -print_params > ./Radx2Grid.params`

For example, a user might choose to change the
"transform_fields_for_interpolation" parameter to TRUE, and in this
example change the "input_name" and "output_name" parameters inside the
"transform_fields" parameter to REF, to transform the reflectivity field
to linear units before interpolation. Once the parameter file is saved,
the parameter file is used by the program using the -params flag. A
parameter file can be used in conjunction with command line flags,
though command line flags supersede whatever is in the parameter file:

`Radx2Grid -params > ./Radx2Grid.params -f $PWD/output/20161006/* -outdir $PWD/grid_linear`

#### **Quick Start Complete!**

If you have successfully run the previous steps then you should now have
a Cartesian gridded NetCDF file to use for further analysis called
ncf_20161006_191339.nc in the grid’ subdirectory. From here, you can
read in the CfRadial or gridded netCDF file using Julia, Python, or
other programming language for further analysis.

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Qs_ncview_lg_ref.png" title="Qs_ncview_lg_ref.png" width="275"
alt="Qs_ncview_lg_ref.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Qs_ncview_ref.png" title="Qs_ncview_ref.png" width="300"
alt="Qs_ncview_ref.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Qs_ncview_lg_vel.png" title="Qs_ncview_lg_vel.png" width="275"
alt="Qs_ncview_lg_vel.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Qs_ncview_vel.png" title="Qs_ncview_vel.png" width="300"
alt="Qs_ncview_vel.png" />