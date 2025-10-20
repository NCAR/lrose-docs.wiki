# CSU RadarTools Tutorial

## **Overview**

This tutorial will walk through the steps to read and convert a raw
radar file, quality control the data (removing unwanted artifacts and
echoes, unfold radial velocity and calculate Kdp), then grid the data,
and finally process the gridded data to end up with hydrometeor
identification, precipitation rates, and DSD information. This is
generally focused on surface polarimetric X, C, or S-band radar. We will
apply a series of corrections

- Unfold radial velocity
- Calculate Kdp
- Apply thresholds to remove non-meteorological data
- Calculate the attenuation and differential attenuation
- Despeckle and remove 2nd trip

Note: Every radar dataset is different -- these steps are for
demonstration purposes only!

## **Modules available from GitHub**


- <https://github.com/ARM-DOE/pyart>
- <https://github.com/CSU-Radarmet/CSU_RadarTools>

## **Scientific Background**


### Kdp calculation

Hubbert, J., and V. N. Bringi. "An iterative filtering technique for the
analysis of copolar differential phase and dual-frequency radar
measurements." Journal of Atmospheric and Oceanic Technology 12.3
(1995): 643-648.

### Attenuation Correction

Carey, L. D., Rutledge, S. A., Ahijevych, D. A., & Keenan, T. D. (2000).
Correcting propagation effects in C-band polarimetric radar observations
of tropical convection using differential propagation phase. Journal of
Applied Meteorology and Climatology, 39(9), 1405-1433.

### QC using standard deviation of the phase and Rho_hv

Ryzhkov, Alexander V., and Dusan S. Zrnic. "Polarimetric rainfall
estimation in the presence of anomalous propagation." Journal of
Atmospheric and Oceanic Technology 15, no. 6 (1998): 1320-1330.

## **Step-by-step Instructions**


The Example file is from the C-band polarimetric SEA-POL radar. The raw
data are in sigmet native format.


## Python Imports

These are the imports needed for the code throughout this tutorial.

```python
import numpy as np
from copy import deepcopy
import os
import pyart
from csu_radartools import csu_kdp
from csu_radartools import csu_misc
import scipy.ndimage as ndi
```


## Convert to CFRADIAL


Convert the data to cfradial data to be more easily transferable to
other programs.
We can do this using RadxConvert from a command line, but we can also do
it from python with the os command.

`mydir = '/Users/bdolan/scratch/LROSE/SEA-POL/ppi/'`

```python
os.system(f'RadxConvert -f {mydir}SEA20190917_071005 -outdir {mydir}cfrad')
```

This will put the output in a directory for the date in directory
'cfrad'.
Now we have a file called:
cfrad.20190917_071006.545_to_20190917_071353.149_SEAPOL_SUR.nc

We can read this into radar with pyart:

```python
radar = pyart.io.read(f'{mydir}cfrad/cfrad.20190917_071006.545_to_20190917_071353.149_SEAPOL_SUR.nc')
```

There are a lot of variables in this file, but the ones of interest
are:
radar.fields.keys()
DBZ: Reflectivity
ZDR: Differential Reflectivity
UNKNOWN_ID_82: Correlation Coefficient
VEL: Radial velocity
SQI: Signal Quality Index
PHIDP: Differential phase
SNR: Signal to noise ratio
</br>

## QC with CSU_Radartools and PyART

Do some quality control using PyART and CSU_Radartools.</br>
Here is the original reflectivity field:
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_origDZ.png" title="SEAPOL_example_origDZ.png"
width="600" alt="SEAPOL_example_origDZ.png" />

#### Special handling for SEA-POL

These are PECULIARS to the SEA-POL data. YMMV</br>

Blanked sector over the wheelhouse

We will look for large blocks of azimuthal jumps to mask them. Get the
difference between each azimuth and look for jumps larger than 30º. If
so, mask the data so it plots correctly.

```python
az_diff = np.diff(radar.azimuth['data'])
jumps = np.where(np.abs(az_diff) >= 30.0)[0]
if len(jumps):
  for f in radar.fields.keys():
     for j in jumps:
        radar.fields[f]['data'][j].mask = True
        radar.fields[f]['data'][j+1].mask = True
```

The new reflectivity field is now masked over the wheelhouse:
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_blankDZ.png" title="SEAPOL_example_blankDZ.png"
width="600" alt="SEAPOL_example_blankDZ.png" />

The correlation coefficient is incorrect, but we can calculate it from UNKNONW_ID_82 field.
Now correct the UNKNOWN_ID_82 field to transform into the correlation coefficient (Again, this is only needed for this data).

ccorr = deepcopy(radar.fields\['UNKNOWN_ID_82'\]\['data'\])

```python
ccorr[ccorr<0] += 65535
ccorr = (ccorr-1)/65533.0
radar.add_field_like('RHOHV','CC',ccorr)
```

#### Calculate Kdp

This method uses the Hubbert and Bringi FIR filter method. We note that
the window / gate spacing must be an even number or it will fail. it
will also calculate the standard deviation of the phase which can be
used to remove non-meteorological data.

```python
def extract_unmasked_data(radar, field, bad=-32768):
    
    """Simplify getting unmasked radar fields from Py-ART"""
    
    dz_um = extract_unmasked_data(radar,'DBZ')
    dp_um = extract_unmasked_data(radar, 'PHIDP')

    # Range needs to be supplied as a variable, and it needs to be the same shape as dzN, etc.
    rng2d, az2d = np.meshgrid(radar.range['data'], radar.azimuth['data'])
    kdN, fdN, sdN = csu_kdp.calc_kdp_bringi(dp=dp_um, dz=dz_um, rng=rng2d/1000.0, thsd=12, gs=250.0, window=7, nfilter=2)

    return radar.fields[field]['data'].filled(fill_value=bad)
```

kdN is the specific differential phase, fdN is the filtered differential
phase, and sdN is the standard deviation of the phase
Add this back into the radar structure.

```python
field_dict = {'data': kdN,
              'units': 'deg/km',
              'long_name': 'specific_differential_phase',
              'standard_name': 'Kdp',
              '_FillValue': '-32768'}
radar.add_field('Kdp', field_dict, replace_existing=True)
```

Make sure the phase is between -180 and 180.

```python
fdN[fdN<-180.0] += 360.0
fdN[fdN>180.0] -= 360.0
```

Save these to the radar object.

```python
radar = radtools.add_field_to_radar_object(kdN, radar, field_name='KDP', units='deg/km', 
                                    long_name='CSU Specific Differential Phase',
                                    standard_name='CSU Specific Differential Phase', 
                                    dz_field='DZQC')
radar = radtools.add_field_to_radar_object(fdN, radar, field_name='FDP', units='deg', 
                                    long_name='CSU Filtered Differential Phase',
                                    standard_name='CSU Filtered Differential Phase', 
                                    dz_field='DZQC')
radar = radtools.add_field_to_radar_object(sdN, radar, field_name='SDP', units='deg', 
                                    long_name='CSU Standard Deviation of Differential Phase',
                                    standard_name='CSU Standard Deviation of Differential Phase', 
                                    dz_field='DZQC')
```

### Removing Non-meteorological Echoes


#### Standard Deviation of Differential Phase 
Sometimes the sdp goes
nuts in high reflectivity regions, and pair this mask with relatively
low dBZ regions. Here I am using a threshold of 10, but I usually do a
sensitivity study to figure out a good value, typically ranging from 10
to 25. However, remember that things like hail can have high sdN.

```python
sdp_mask = csu_misc.differential_phase_filter(sdN, thresh_sdp=13)
sdp_mask = np.logical_and(sdp_mask, radar.fields['DBZ']['data'] <= 10)

old_var_mask = deepcopy(radar.fields['DBZ']['data'].mask)
new_var_mask = np.logical_or(old_var_mask, sdp_mask)
radar.fields['DBZ']['data'].mask = new_var_mask
```

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_sdpDZ.png" title="SEAPOL_example_sdpDZ.png"
width="600" alt="SEAPOL_example_sdpDZ.png" />
Well that didn't get us vary far (this is not unexpected given the RF
interference with this particular dataset). But we have other tools at
our disposal, and this is usually paired with another filter like rho_hv
or SQI.

#### SQI and/ or Rho_HV

Here I'm using SQI because it's available in the Sigmet data. We have
found that 0.35 is an ok threshold for now.

```python
sq_mask = radar.fields['SQI']['data'] < 0.35
```

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_sqDZ.png" title="SEAPOL_example_sqDZ.png"
width="600" alt="SEAPOL_example_sqDZ.png" />
And for the heck of it, Rho_hv threshold of 0.8 for that extra little
bit.

```python
rho_mask = ccorr < 0.8
```

Much better, but now we need a despeckler to pick up those random
points.

#### Despeckler

We found that 4 gates works pretty well for this data. (remember that
dz_um is the unmasked reflectivity that has the above corrections
already applied).

```python
mask_ds = csu_misc.despeckle(dz_um, ngates=4)
```

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_despeckDZ.png"
title="SEAPOL_example_despeckDZ.png" width="600"
alt="SEAPOL_example_despeckDZ.png" />

Looking pretty good!

#### Insect Filter

Occasionally you will need to remove insects. This typically has high
Zdr and moderate reflectivity. There is an insect_filter built into
CSU_Radartools.
Note: This image does not have any insects so there is no change when
applying this field, but here is how one does that.

```python
insect_mask = csu_misc.insect_filter(dz_um, zdr_um,  
    dz_range=[[-100,_10],_[10,_15],_[15,_20],_[20,_25],_[25,_30],_[30,_35]],
    dr_thresh=[1, 1.3, 1.7, 2.1, 2.5, 2.8])
```

#### Second Trip

Second trip can be hard to blanket-remove with any one variable, unless
you have Ldr, in which case 2nd trip often shows up as positive values.
The following methodology was developed by Dr. B. Fuchs and was found to
work well on the SEA-POL data, using a smoothed SQI field. As always, be
sure to use with caution on other datasets.

```python
sm_g_rad = 5
sqi_smooth = ndi.gaussian_filter(radar.fields['SQI']['data'], (sm_g_rad, sm_g_rad), mode='nearest')
second_trip_flag = np.ma.getdata((sqi_smooth <= 0.12))
```

As with the insects, this is example does not have 2nd trip, and
therefore this filter does not do anything.

## Attenuation Correction

This methodology is based on Carey et al. 2000.
Basically it calculates (or uses a default) coefficient in the A= a
Kdp^b equation.

```python
gate_heights = deepcopy(radar.get_gate_x_y_z(0)[-1]/1000.0)
for ins in range(1, radar.nsweeps):
    gate_heights = np.concatenate((gate_heights, radar.get_gate_x_y_z(ins)[-1]/1000.0)) # want it in km
```

This is an experimental piece of CSU_Radartools and has not been implemented on the main branch.

```python
zcorr, satt, zaa = csu_atten_corr.calc_atten(radar.fields['DBZ']['data'], 
           radar.fields['DP']['data'], 
           kd=radar.fields['KDP']['data'], 
           height=gate_heights, a_default=-0.15, deva=0.10, 
           bad=np.nan, force_default=False, phase_diff_calc=True,
           min_pts=150)
```


<table>
<thead>
<tr>
<th><p>Original</p></th>
<th><p>Corrected</p></th>
</tr>
</thead>
<tbody>
<tr>
<td><figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_despeckDZ.png"
title="SEAPOL_example_despeckDZ.png" width="600" />
<figcaption>SEAPOL_example_despeckDZ.png</figcaption>
</figure></td>
<td><figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_attenDZ.png" title="SEAPOL_example_attenDZ.png"
width="600" />
<figcaption>SEAPOL_example_attenDZ.png</figcaption>
</figure></td>
</tr>
</tbody>
</table>

And to add in the differential reflectivity correction, we can specify diff_atten = True to use the correct coefficients.

```python
zdrcorr, sadptt, zdpa = csu_atten_corr.calc_atten(radar.fields['ZDR']['data'], 
           radar.fields['DP']['data'], 
           kd=radar.fields['KDP']['data'], 
           height=gate_heights, a_default=-0.15, deva=0.10, 
           bad=np.nan, force_default=False, phase_diff_calc=True,
           min_pts=150,diff_atten = True)
```

<table>
<thead>
<tr>
<th><p>Original</p></th>
<th><p>Corrected</p></th>
</tr>
</thead>
<tbody>
<tr>
<td><figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_ZDR.png" title="SEAPOL_example_ZDR.png"
width="600" />
<figcaption>SEAPOL_example_ZDR.png</figcaption>
</figure></td>
<td><figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_attenDR.png" title="SEAPOL_example_attenDR.png"
width="600" />
<figcaption>SEAPOL_example_attenDR.png</figcaption>
</figure></td>
</tr>
</tbody>
</table>

## Unfolding Radial Velocity

In PyART, there are several ways to automatically unfold the radial
velocity field around the Nyquist. They all have strengths and
weaknesses, and I usually try them all to see what works best on a given
dataset. It happens that for this one, a simple unwrapping dealias works
pretty well.

- pyart.correct.dealias_fourdd
- pyart.dealias_region_based
- pyart.correct.dealias_unwrap_phase


NOTE: SEA-POL Nyquist is 15.9 m/s for this scan.

```python
corrected_velocity =  pyart.correct.dealias_unwrap_phase(radar, vel_field='VEL', corr_vel_field='CV')
corr_vel_region = pyart.correct.dealias_region_based(radar,vel_field='VEL',nyquist_vel=15.9)
```

<table>
<thead>
<tr>
<th><p>Original</p></th>
<th><p>Unwrap Phase</p></th>
<th><p>Region Based</p></th>
</tr>
</thead>
<tbody>
<tr>
<td><figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_VEL.png" title="SEAPOL_example_VEL.png"
width="600" />
<figcaption>SEAPOL_example_VEL.png</figcaption>
</figure></td>
<td><figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_unwrapCV.png"
title="SEAPOL_example_unwrapCV.png" width="600" />
<figcaption>SEAPOL_example_unwrapCV.png</figcaption>
</figure></td>
<td><figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/SEAPOL_example_regionCV.png"
title="SEAPOL_example_regionCV.png" width="600" />
<figcaption>SEAPOL_example_regionCV.png</figcaption>
</figure></td>
</tr>
</tbody>
</table>

We can see that there are some errors in this correction method.
Sometimes this method works better with unfiltered data, and I could
probably play with the parameters a bit to clean it up, but the
phase-based method worked pretty good so we will go with that.

## Grid data with Radx2Grid

Once we are happy with the changes we've made, we can write out a file
with pyart.

```python
cfqcfile = f'{mydir}SEA20190917_071005_qced.cfrad.nc'
pyart.io.write_cfradial(cfqcfile,radar)
```

And we can setup the things for calling Radx2Grid from the command line.

```python
params_file = Radx2Grid.seapol.piston.cart
outpath = f'{mydir}/grid'
radgrid_command = f'Radx2Grid -params {params_file} -f {cfqcfile} -outdir {outpath}'
os.system(radgrid_command)
```