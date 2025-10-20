# QPE Considerations

### **Overview**

The goal of RadxQpe is to provide the best two-dimensional estimate of
precipitation rates at ground level. To do so, RadxQpe must account for
elevated terrain, areas of weak signal, and the height of the radar
beam. This page will walk through how the application handles these
factors to produce the end result.

### **Elevated Terrain**

In certain regions, mountain ranges block radar beams at lower elevation
angles, as shown in the example of a 0.5º elevation sweep from northern
Taiwan below (left image). The white oval highlights weak reflectivity
values in the middle of the east-west line of intense reflectivity
values. The region of weak reflectivity corresponds to beam blockage by
Taiwan's Central Mountain Range (fractional value; right image).

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_dbz_0pt5_annotated.png"
title="Rate_dbz_0pt5_annotated.png" width="550"
alt="Rate_dbz_0pt5_annotated.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/beame_0pt5.png" title="beame_0pt5.png" width="550"
alt="beame_0pt5.png" />

However, radars often scan three-dimensional volumes and at a higher
elevation angle of 1.5º, the band of intense reflectivity values in the
oval is no longer discontinuous (left image) and the beam blockage is
far weaker (right image).

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_dbz_1pt5_annotated.png"
title="Rate_dbz_1pt5_annotated.png" width="550"
alt="Rate_dbz_1pt5_annotated.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/beame_1pt5.png" title="beame_1pt5.png" width="550"
alt="beame_1pt5.png" />

RadxQpe takes advantage of the three-dimensional radar volume to look at
different elevation angles in regions where terrain exists to find to
elevation angles closest to but above ground level. This process is done
by linking to the output from RadxBeamBlock in the RadxQpe [parameter
file](RadxQpe#important-parameters). The
default choice for the maximum fractional beam blockage is 0.25. While
the estimated precipitation rate from lowest elevation angle in the
RadxRate file (left image) is discontinuous, RadxQpe's estimate of
surface precipitation (right image) includes the precipitation rates
occurring above the Taiwanese mountain range.

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rhybrid_annotated2.png"
title="Rate_rhybrid_annotated2.png" width="550"
alt="Rate_rhybrid_annotated2.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Qpe_rhybrid_annotated2.png" title="Qpe_rhybrid_annotated2.png"
width="550" alt="Qpe_rhybrid_annotated2.png" />

### **Signal Quality**

Factors that impact the signal quality include poor signal to noise
ratios and the strength of the rain rate. If the input radar data
includes the signal to noise ratio (SNR) as a variable, RadxQpe will use
the [minimum threshold](RadxQpe#additional-parameters-to-edit)
to determine if the data quality if sufficient or if data from a higher
elevation angle is needed. If SNR doesn't exist, RadxQpe will calculate
the SNR from the reflectivity field.

RadxQpe also allows the user to set the [minimum valid precipitation
rate](RadxQpe#additional-parameters-to-edit)
(mm/hr). Any precipitation rates below this threshold will be set to 0.

The two images below show the precipitation rate from RadxRate (left
image; 0.5º elevation angle) and RadxQpe (right image). In the RadxRate
image, the dark blue color (associated with precipitation rates less
than 1 mm/hr) covers a large area, whereas the RadxQpe image shows far
less coverage of the lightest precipitation rates (the minimum valid
rate was 0.5 mm/hr for this example).

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rhybrid2.png" title="Rate_rhybrid2.png" width="550"
alt="Rate_rhybrid2.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Qpe_rhybrid2.png" title="Qpe_rhybrid2.png" width="550"
alt="Qpe_rhybrid2.png" />

### **Radar Beam Height**

Due to refraction and curvature of the earth, the height of a radar beam
increases with increasing range. Thus, at large distances from the
radar, the 0.5º sweep is several km above the ground. Since RadxQpe aims
to return the estimated *surface* precipitation, the user can set a
[maximum beam
height](RadxQpe#additional-parameters-to-edit)
above which the precipitation rate will be set to 0.

The two images below show the precipitation rate from RadxRate (left
image; 0.5º elevation angle) and RadxQpe (right image). In the example
below, the maximum beam height was set to 4 km above mean sea level. All
data beyond ~150 km has been removed due to this height requirement.

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rhybrid2.png" title="Rate_rhybrid2.png" width="550"
alt="Rate_rhybrid2.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Qpe_rhybrid2.png" title="Qpe_rhybrid2.png" width="550"
alt="Qpe_rhybrid2.png" />

### **Flowchart**

A flowchart that describes the order of RadxQpe decisions from [Dixon et
al. (2015)](#references) is shown below.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Qpe_flowchart.png" title="Qpe_flowchart.png" width="350" />
<figcaption>Qpe_flowchart.png</figcaption>
</figure>

### **References**

Dixon, M. J., J. W. Wilson, T. M. Weckwerth, D. Albo, and E. J.
Thompson, 2015: A dual-polarization QPE method based on the NCAR
particle ID algorithm: Description and preliminary results. 37th Conf.
on Radar Meteorology, Norman, OK, Amer. Meteor. Soc., 9A.1.
[Link](https://ams.confex.com/ams/37RADAR/webprogram/Paper275705.html)