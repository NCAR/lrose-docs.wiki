## How to install LROSE source on a Mac?

1\. Download the
**[lrose-core-20200701.src.mac_osx.tgz](https://github.com/NCAR/lrose-core/releases/download/lrose-core-20200701/lrose-core-20200701.src.mac_osx.tgz)**
tar file.

2\. Build LROSE by running the python script:

- Untar


`tar xvfz lrose-core-20200701.src.mac_osx.tgz`

- To build and install into the default directory: `/usr/local/lrose`


`cd lrose-core-20200701.src.mac_osx`

`./build_src_release.py`

Or set an install directory:

`./build_src_release.py --prefix /my/install/dir`

3\. You are done with the lrose installation! Check **[HawkEye and Wind
tools
installation](http://wiki.lrose.net/index.php/Mac-Homebrew-Installation#HawkEye_and_wind_tools_.28VORTRAC.2C_SAMURAI.2C_FRACTL.29_installation)**
if you are in need of these tools, otherwise go to the
**[documentation](http://wiki.lrose.net/index.php/Main_Page#Convert)**
to learn how to run LROSE tools!