### **Overview**

RadxPid uses polarimetric variables to provide a best estimate of the
dominant particle type at every gate within the three-dimensional scan.
The categorization is done by using a fuzzy logic algorithm, which
describes the likelihood that different ranges of polarimetric variables
are produced by different particles. RadxPid uses the method described
by [Vivekanadan et al. (1999)](#references) and this page will highlight the most important concepts in the algorithm.

### **Fuzzy Logic Basics**

As described in [Vivekanadan et al. (1999)](#references),
fuzzy logic methods are similar to probabilistic methods in that they
describe uncertainty on a scale from 0 to 1, except fuzzy logic
categories do not have hard boundaries. For example, radar gates that
have rain or hail can have similar reflectivity values, although rain is
more likely to have weaker reflectivity values than hail. The fuzzy
logic method assigns a likelihood (i.e., a membership value p) that rain
or hail is associated with a particular reflectivity value defined by a
membership function as shown in the image below. Membership functions
can be created for a single polarimetric variable and combinations of
polarimetric variables. Thus, membership functions are applied to the
polarimetric data at each gate, providing a membership value (from 0
to 1) for each particle type and polarimetric variable/combination. Each
membership value is then multiplied by a predetermined weight and the
weighted values from each polarimetric variable/combination are summed,
which produces an aggregation value for each particle category. The
particle type associated with the largest aggregation value is
determined to be the dominant particle type and the gate is assigned the
corresponding PID value.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Fuzzy_logic_ex.png" title="Fuzzy_logic_ex.png" width="400" />
</figure>

### **Fuzzy Logic in RadxPid**

The membership functions and weights are all set in the [PID
thresholds](RadxPid) file. Due to variations in the polarimetric responses of particles to
radar wavelength and transmission, different relationships are required
for different radars (e.g., S- vs X-band, simultaneous vs alternating
transmission). The following examples will all assume a [simultaneously
transmitting
S-band](https://github.com/NCAR/lrose-docs/blob/master/images/wiki_files/Pid_thresholds.sband.shv.txt)
radar (e.g., WSR-88D).

*Note: although no polarimetric membership functions are perfect, the
following relationships have been tested in a variety of environments.
We recommend not editing the membership functions unless the user has
ample experience.*

18 PID categories are possible, including categories like heavy rain and
insects (lines 14-31; order corresponds to the returned numerical PID
value). Weights for temperature, $`Z_H`$, $`Z_{DR}`$, $`K_{DP}`$,
$`LDR`$, $`\rho_{HV}`$, $`\sigma(Z_{DR})`$, and $`\sigma(\phi_{DP})`$
are assigned on line 63. Absolute thresholds are included in lines
67-95. For example, any gates where $`Z_{DR} <= 0`$ will return a
membership value of 0 for Heavy Rain (line 81).

The single-variable membership functions are described in lines 106-123.
The first column describes the polarimetric variable ($`Z_H`$) and the
PID category, the second column describes the full range of $`Z_H`$
values considered, and the remaining columns describe the membership
function shape. An example of the $`Z_H`$ membership function for Heavy
Rain is shown in the image below. Below 40 dBZ (column 3) and above 60
dBZ (column 6) the membership value is 0, between 45 and 55 dBZ (columns
4 and 5) the membership value is 1, and between 40-45 dBZ and 55-60 dBZ
the membership function transitions linearly. Categories with only 3
columns either indicate that the membership value remains 1 at the end
of the $`Z_H`$ range or that the decrease to 0 occurs linearly to end of
the range.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Hr_zh_sband_memfunc.png" title="Hr_zh_sband_memfunc.png"
width="500" />
</figure>

The remainder of the file describes the two-dimensional membership
functions. An example of the $`Z_H`$-$`Z_{DR}`$ membership function for
Heavy Rain is shown below (lines 170-180). Yellow regions indicate where
the membership value is 1 and blue regions indicate the linear
transition from 1 to 0. In the PID thresholds file, the distribution of
likely $`Z_{DR}`$ values for Heavy Rain shifts to larger values as
$`Z_H`$ increases. Raindrops become increasingly oblate as they grow, in
contrast to hail, which has $`Z_{DR}`$ values closer to 0 since hail is
more spherical.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Hr_zh_zdr_sband_memfunc.png"
title="Hr_zh_zdr_sband_memfunc.png" width="500" />
</figure>

An example of all the membership functions for $`Z_H`$-$`Z_{DR}`$ and
$`Z_H`$-$`K_{DP}`$ are shown below ([Vivekanadan et al.
1999](#references)).
The amount of overlap between the different PID categories reinforces
the need for the fuzzy logic algorithm. Many different hydrometeors have
similar polarimetric values. Additional two-dimensional membership
functions exist for $`Z_H`$-$`LDR`$, $`Z_H`$-$`\rho_{HV}`$,
$`Z_H`$-$`T`$, $`Z_H`$-$`\sigma(Z_{DR})`$, and
$`Z_H`$-$`\sigma(\phi_{DP})`$.

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Memfunc_all.png" title="Memfunc_all.png" width="500"
alt="Memfunc_all.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Memfunc_all_kdp.png" title="Memfunc_all_kdp.png" width="500"
alt="Memfunc_all_kdp.png" />

### **Example**

An example of RadxPid output from a radar in northern Taiwan is shown
below. The orange, brown, and red colors indicate light, moderate, and
heavy rain, respectively. The blue and purple colors at larger range
indicate dry and wet snow and reflect the increasing beam height with
range (note: this sweep is from a 1.5º elevation angle).

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Hawkeye_pid.png" title="Hawkeye_pid.png" width="700" />
</figure>

### **References**

Vivekanandan, J., Zrnic, D. S., Ellis, S. M., Oye, R., Ryzhkov, A. V., &
Straka, J. (1999). Cloud Microphysics Retrieval Using S-Band
Dual-Polarization Radar Measurements, Bulletin of the American
Meteorological Society, 80(3), 381-388.
[Link](https://doi.org/10.1175/1520-0477(1999)080%3C0381:CMRUSB%3E2.0.CO;2)