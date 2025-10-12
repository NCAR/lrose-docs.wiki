### **VORTRAC tutorial**

This workflow will go through the steps to run VORTRAC, and provide
gridded radar data, a center file (.csv) and the XML file. For more
information on how to obtain the gridded radar files from the raw radar
files, please refer to the **[grid
tutorial](http://wiki.lrose.net/index.php/Elle_grid)**.

#### **Set up the environment and XML file on the command line**

1.  Download the
    [vortrac_tutorial.tar.gz](https://drive.google.com/file/d/18Z9PC6-a2lqMkaFEbecZ3Fsy8lMFmkPl/view?usp=sharing)
    file

<!-- -->

2.  Extract contents into the desired directory

- Create a new folder called <b> vortrac_example </b> (or the user's
  desired directory)

`mkdir ~/vortrac_example`

- Move the tar file to the <b> vortrac_example </b> folder

`mv vortrac_tutorial.tar.gz ~/vortrac_example`

- Extract contents

`tar -zxvf vortrac_tutorial.tar.gz`

You'll end up with a directory that includes the gridded radar data, a
center file (.csv) and the XML file to run VORTRAC.

3.  Create the following folders under the same directory as the XML
    file, center file, and the folder of **radar**

`mkdir cappi`

`mkdir center`

`mkdir choosecenter`

`mkdir pressure`

`mkdir vtd`

You'll end up with a directory that includes **6 folders**, **one XML
file** and **one center (.csv) file**.

4.  Modify the XML file

- Set the directory. Find the line starting with `dir` and `centers`,
  and modify them to your current directory. (8 lines in total)

In the tutorial, you do not need to modify further parameters, but we
recommend the users go through the details about the **[XML
configuration](http://wiki.lrose.net/index.php/VORTRAC#Configuration)**.

#### **Execute VORTRAC**

1.  Run VORTRAC

`/path/to/vortrac/bin/vortrac`