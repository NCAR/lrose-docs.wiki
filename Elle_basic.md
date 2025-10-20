### Basic LROSE (Elle version) tutorial

This workflow will convert a single raw radar file to the CfRadial
format and estimate the surface rain rate. Note, the current parameter
files are currently optimized to work on Unix systems. This workflow is
one way to test that the applications have been installed properly.

For more information, refer to the following pages on how LROSE
[calculates KDP](KDP_estimation), estimates the [dominant PID
category](RadxPid_fuzzylogic), calculates [rain
rates](RadxRate_equations), and estimates the [surface precipitation
rate](RadxQpe_expanded).

#### **Run each program one by one on the command line**

1.  Download the
    [elle_basic.tar.gz](https://drive.google.com/file/d/124wMPHMNZyc0_316rya9KTm_5N42kTI9/view?usp=sharing)
    file

<!-- -->

2.  Extract contents into the desired directory

`tar -zxvf elle_basic.tar.gz`

You'll end up with a directory structure that includes files to set
environment variables, data required to run some of the programs, the
raw radar file, and a sample script that will run all the programs in
one go.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Elle_basic_ls.png" title="Elle_basic_ls.png" width="600" />
</figure>

3.  In /elle_basic/env_dirs, edit the directories (note: there is
    purposely no slash at the beginning of PROJ). Together, HOMED/PROJ
    should direct you to the elle_basic directory. RAW is the full path
    to the raw radar data in /elle_basic.

`export HOMED="/path/to/home/directory"`
`export PROJ=“short/path/to/elle_basic”`
`export RAW="/path/to/elle_basic/raw"`

4.  Set the variables in the terminal and set the date. Print out the
    directory structure to make sure it's pointing to the right
    directory.

`source env_dirs`
`source env_vars`
`export days=“20170602”`
`echo $HOMED/$PROJ`

5.  Convert the raw file to a CfRadial file

`RadxConvert -params ./params/RadxConvert.* -f $RAW/$RADAR_NAME/$days/*.raw*`

6.  Run RadxRate to calculate Kdp, the PID, and various rain rates

`RadxRate -params ./params/RadxRate.* -f ./convert/$RADAR_NAME/$days/*.nc`

7.  Run RadxQpe to estimate the near-surface rainfall using the hybrid
    method

`RadxQpe -params ./params/RadxQpe.* -f ./rate/$RADAR_NAME/$days/*.nc`

8.  In the elle_basic directory, you should now see 3 new directories:
    convert, rate, and qpe. You can look through the the files in those
    directories to inspect the new files and check the quality of the
    data.

#### **Run programs from a sample script**

1.  Follow steps 1-3 from the section above.

<!-- -->

2.  Edit directories in run_radx.sh script (lines 3 and 12)

`cd /PATH/TO/elle_basic`
`rdir="/PATH/TO/lrose/bin"`

3.  Make the file executable, if it isn't already

`chmod u+x run_radx.sh`

4.  Run shell script/li\>

`./run_radx.sh`

5.  In the elle_basic directory, you should now see 3 new directories:
    convert, rate, and qpe. You can look through the the files in those
    directories to inspect the new files and check the quality of the
    data.

#### **Example output**

Shown below are some HawkEye snapshots of data from the files created
during each step. Example of the reflectivity field displayed in HawkEye
created by RadxConvert.

To run the HawkEye dmg, use the following command and then select files
in the File menu:

`/Applications/HawkEye.app/Contents/MacOS/HawkEye -params /path/to/elle_basic/params/HawkEye.params.gen`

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