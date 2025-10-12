### **How to install LROSE on a Mac?**

1\. Download, install, and run **[Homebrew](https://brew.sh/)**

2\. Download the LROSE-core formula
**[lrose-core.rb](https://github.com/NCAR/lrose-core/releases/download/lrose-core-20210216/lrose-core.rb)**

3\. In a terminal, install lrose-core:


`brew install lrose-core.rb`

> **Important Note:** If users have the previous versions of lrose
> installed, please uninstall them first before install the new version.
>
>
> `brew uninstall lrose-core`
>
> `brew uninstall lrose-cyclone`
>
> `brew uninstall lrose-blaze`

### **HawkEye and wind tools (VORTRAC, SAMURAI, FRACTL) installation**

Users are not required to install HawkEye, VORTRAC, SAMURAI, and FRACTL
to run LROSE, unless users are in need of these tools. However, these
tools depend on installing lrose-core first.

- **[HawkEye](http://wiki.lrose.net/index.php/HawkEye)** installation:


Download the disk images:

- - **[HawkEye.dmg](https://github.com/NCAR/lrose-core/releases/download/lrose-core-20200701/HawkEye.dmg)**:
    HawkEye polar radar display
  - **[HawkEye-Elle.dmg](https://github.com/NCAR/lrose-core/releases/download/lrose-core-20200701/HawkEye_Elle.dmg)**:
    HawkEye with soloii-like editing capability

**Important Note: All disk images are only for MacOS 10.15.**

- **[VORTRAC](http://wiki.lrose.net/index.php/VORTRAC)** (Vortex Object
  Radar Tracking and Circulation) installation:


There are two ways to install VORTRAC:

- - Download the disk image:
    **[vortrac.dmg](https://github.com/NCAR/lrose-core/releases/download/lrose-core-20200701/vortrac.dmg)**
  - Download the lrose-vortrac formula
    **[lrose-vortrac.rb](https://github.com/NCAR/lrose-core/releases/download/lrose-core-20200701/lrose-vortrac.rb)**



In a terminal, type:

`brew install lrose-vortrac.rb`

<!-- -->


The code for VORTRAC can be found at:
**[<https://github.com/mmbell/vortrac/>](https://github.com/mmbell/vortrac/)**

**Users are suggested to install VORTRAC via lrose-vortrac formula if
their MacOS systems are below 10.15.**

- **[SAMURAI](http://wiki.lrose.net/index.php/SAMURAI)** (Variational
  multi-Doppler retrieval and analysis package) installation:
  - Download the lrose-samurai formula
    **[lrose-samurai.rb](https://github.com/NCAR/lrose-core/releases/download/lrose-core-20200701/lrose-samurai.rb)**
  - In a terminal, type:



`brew install lrose-samurai.rb`

<!-- -->


The code for SAMURAI can be found at:
**[<https://github.com/mmbell/samurai/>](https://github.com/mmbell/samurai/)**

- **[FRACTL](http://wiki.lrose.net/index.php/FRACTL)** (Fast Reorder and
  CEDRIC Technique in LROSE multi-Doppler retrieval) installation:
  - Download the lrose-samurai formula
    **[lrose-fractl.rb](https://github.com/NCAR/lrose-core/releases/download/lrose-core-20200701/lrose-fractl.rb)**
  - In a terminal, type:



`brew install lrose-fractl.rb`

4\. You are done with the installation! The LROSE apps will be under:
`/usr/local/bin/RadxConvert`. Go to the
**[documentation](http://wiki.lrose.net/index.php/Main_Page#Convert)**
to learn how to run LROSE tools!