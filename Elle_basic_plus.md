# Basic+ LROSE (Elle version) tutorial

Like the basic elle tutorial, this workflow will convert a single raw
radar file to the CfRadial format and estimate the surface rain rate,
with the added tasks of estimating the sounding at the radar from GFS
analysis and running RadxBeamBlock. Note, the current parameter files
are currently optimized to work on Unix systems. This workflow is one
way to test that the applications have been installed properly.

For more information, refer to the following pages on how LROSE
[calculates KDP](KDP_estimation), estimates the [dominant PID
category](RadxPid_fuzzylogic), calculates [rain
rates](RadxRate_equations), and estimates the [surface precipitation
rate](RadxQpe_expanded).

### **Run each program one by one on the command line**

1.  Download the
    [elle_sound_bb.tar.gz](https://drive.google.com/file/d/1FnxZMv1cmr6enP9S9nU-bqYLynq05OtU/view?usp=sharing)
    file

<!-- -->

2.  Extract contents into the desired directory

`tar -zxvf elle_sound_bb.tar.gz`

You'll end up with a directory structure that includes files to set
environment variables, the raw radar files, and a sample script that
will run all the programs in one go.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Elle_sound_bb_dirs.png" title="Elle_sound_bb_dirs.png"
width="600" />
</figure>

3.  In /elle_sound_bb/env_dirs, edit the directories (note: there is
    purposely no slash at the beginning of PROJ). Together, HOMED/PROJ
    should direct you to the elle_sound_bb directory. RAW is the full
    path to the raw radar data in /elle_sound_bb.

`export HOMED="/path/to/home/directory"`
`export PROJ=“short/path/to/elle_sound_bb”`
`export RAW="/path/to/elle_sound_bb/raw"`

4.  Set the variables in the terminal and set the date. Print out the
    directory structure to make sure it's pointing to the right
    directory.

`source env_dirs`
`source env_vars`
`export days=“20170602”`
`export daysbb="20170602"`
`echo $HOMED/$PROJ`

5.  Download the GFS analysis from this
    [website](https://www.ncdc.noaa.gov/data-access/model-data/model-datasets/global-forcast-system-gfs).
    Select the AIRS option for the 0.5º domain, which is the first GFS
    option available. Since the tutorial includes two different files,
    select all UTC cycles and enter the start and end dates (02 Jun
    2017). Select the batch option and enter your email. Download the
    data when your order is ready and put it in a folder named gfs
    within the elle_sound_bb directory.

<!-- -->

6.  Download the [SRTM topography
    data](https://www.earthdata.nasa.gov/data/instruments/srtm/data-access-tools). More details on how to download the data using wget are shown in the [RadxBeamBlock
    documentation](RadxBeamBlock#digital-elevation-model-data).
    *Note: the folder is approximately 22 GB.* 

7.  In the params folder, modify line 53 of RadxBeamBlock.RCWF.new to
    indicate the directory of the unzipped topographic data.

<!-- -->

8.  Convert the raw file to a CfRadial file

`RadxConvert -params ./params/RadxConvert.* -f $RAW/$RADAR_NAME/$days/*.raw*`

9.  Run RadxBeamBlock for the RCWF radar location

`RadxBeamBlock -params ./params/RadxBeamBlock.$RADAR_NAME.*`

10. Convert the GFS Grib2 files to Mdv (Grib2toMdv) and then extract the
    sounding closest to the RCWF radar (Mdv2SoundingSpdb)

`Grib2toMdv -params ./params/Grib2toMdv.* -f ./gfs/*.grb2`
`Mdv2SoundingSpdb -params ./params/Mdv2SoundingSpdb.* -f ./gfs/mdv/*/*.mdv`

11. Run RadxRate to calculate Kdp, the PID, and various rain rates

`RadxRate -params ./params/RadxRate.* -f ./convert/$RADAR_NAME/$days/*.nc`

12. Run RadxQpe to estimate the near-surface rainfall using the hybrid
    method

`RadxQpe -params ./params/RadxQpe.* -f ./rate/$RADAR_NAME/$days/*.nc`

13. In the elle_sound_bb directory, you should now see 3 new
    directories: convert, rate, and qpe. You can look through the the
    files in those directories to inspect the new files and check the
    quality of the data.

### **Run programs from a sample script**

1.  Follow steps 1-3 and 5-7 from the section above.

<!-- -->

2.  Edit directories in run_radx.sh script (lines 3 and 12)

`cd /PATH/TO/elle_sound_bb`
`rdir="/PATH/TO/lrose/bin"`

3.  Make the file executable, if it isn't already

`chmod u+x run_radx.sh`

4.  Run shell script

`./run_radx.sh`

5.  In the elle_sound_bb directory, you should now see 3 new
    directories: convert, rate, and qpe. You can look through the the
    files in those directories to inspect the new files and check the
    quality of the data.

### **Example output**

Shown below are some HawkEye snapshots of data from the files created
during each step.

Example of the beam blockage fraction (0-1) from RadxBeamBlock. In this
tutorial, output from RadxQpe will look for the lowest elevation angle
with \< 0.25 blockage.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Radxbeamblock_beame.png" title="Radxbeamblock_beame.png"
width="1000" />
</figure>

Example of the reflectivity field displayed in HawkEye created by
RadxConvert.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Radxconvert_dbz.png" title="Radxconvert_dbz.png"
width="1000" />
</figure>

Example of the Kdp field displayed in HawkEye created by RadxRate.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Radxrate_kdp.png" title="Radxrate_kdp.png" width="1000" />
</figure>

Example of the hybrid rain rate field displayed in HawkEye created by
RadxRate.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Radxrate_hybrid_low.png" title="Radxrate_hybrid_low.png"
width="1000" />
</figure>

Example of the estimated surface rain rate field displayed in HawkEye
created by RadxQpe.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Radxqpe_hybrid.png" title="Radxqpe_hybrid.png" width="1000" />
</figure>