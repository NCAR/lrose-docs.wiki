# Precipitation Relationships in LROSE

### **Overview**

RadxRate estimates the precipitation rate at each gate within a
three-dimensional radar volume. RadxRate includes several equations for
estimating precipitation rate, which can be tuned by the user for a
specific environment and precipitation type. All coefficients for the
equations are edited in the
[rate](RadxRate#4-rate-specific-parameter-file)
parameter file. This page will walk through these equations.

##### **Polarimetric-based estimates**

###### **R(Z)**

R(Z) equations are a simple way of estimating precipitation rates from
the horizontal reflectivity factor (Z) and take the following form:

<div style='text-align: center;'>

$`R(Z)=aZ^b`$

</div>

Many variations of this equation exist, depending on the precipitation
type (e.g., convective or stratiform, tropical or mid-latitude). An
example of the estimated precipitation from northern Taiwan using a
tropical version of the equation ($`R(Z)=0.027366Z^{0.69444}`$) is shown
in the image below. Since this example is from the lowest elevation
angle, the echoes within ~150 km should all correspond to rain. R(Z)
coefficients have been estimated for dry snow
($`R(Z)=0.0365Z^{0.625}`$), but aren't shown here given the warm
environment near Taiwan.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rzh.png" title="Rate_rzh.png" width="600" />
</figure>

###### **R(Z, ZDR)**

R(Z) relationships are known to be overly simplistic, as reflectivity
depends on both hydrometeor size and concentration and single
polarization only captures hydrometeor size in one dimension. Including
ZDR helps mitigate the impact of big drops on Z. R(Z, ZDR) relationships
take the form:

<div style='text-align: center;'>

$`R(Z,Z_{DR}) = aZ^bZ_{DR}^c`$

</div>

An example of the estimated precipitation using coefficients from
[Berkowitz et al.
(2013)](#references)
is shown below ($`R(Z,Z_{DR}) = 0.0067Z^{0.927}Z_{DR}^{-3.43}`$).

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rzhzdr.png" title="Rate_rzhzdr.png" width="600" />
</figure>

###### **R(KDP)**

KDP has been used to estimate precipitation due to its relationship to
the rain water content that slows down the propagating wave. Benefits of
R(KDP) algorithms include insensitivity to radar calibration,
attenuation, partial beam blockage, and ground clutter ([Zrnić and
Ryzhkov 1996](#references)), though [care must be taken](KDP_estimation) in the choice of filters used to calculate KDP and in Mie-scattering regimes. In RadxRate, R(KDP) takes the following form:

<div style='text-align: center;'>

$`R(K_{DP}) = sign(K_{DP})a\left|K_{DP}\right|^b`$

</div>

An example of the estimated precipitation using coefficients from
[Berkowitz et al. (2013)](#references) is shown below
($`R(K_{DP}) = sign(K_{DP})44.0\left|K_{DP}\right|^{0.822}`$). Note that
R(KDP) output has more missing data than other algorithms.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rkdp.png" title="Rate_rkdp.png" width="600" />
</figure>

###### **R(KDP, ZDR)**

Like R(Z, ZDR) algorithms, R(KDP, ZDR) algorithms combine the rain water
content and particle size information that can be inferred from KDP and
ZDR. In LROSE, these algorithms take the following form:

<div style='text-align: center;'>

$`R(K_{DP},Z_{DR}) = sign(K_{DP})a\left|K_{DP}\right|^bZ_{DR}^c`$

</div>

An example of the estimated precipitation using coefficients from
[Bringi and Chandrasekar (2001)](#references) and [Brandes et al.
(2002)](#references) is shown below
($`R(K_{DP},Z_{DR}) = sign(K_{DP})90.8\left|K_{DP}\right|^{0.93}Z_{DR}^{-2.86}`$).
Note that R(KDP, ZDR) output has more missing data than other
algorithms.

<figure>
<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rkdpzdr.png" title="Rate_rkdpzdr.png" width="600" />
</figure>

##### **PID-based estimates**

In addition to the aforementioned relationships that estimate
precipitation rates directly from polarimetric variables, RadxRate
includes relationships that prescribe different relationships based on
the dominant hydrometeor type inferred from the polarimetric radar data.
For example, these PID-based algorithms will use different equations for
gates dominated by large raindrops and dry snow. All require the PID
algorithm to be applied to the radar volume, which is done in an earlier
step of RadxRate.

###### **NCAR Hybrid**

The NCAR Hybrid method applies some of the aforementioned precipitation
rate equations to different PID categories. The method is described in
the logical decision tree below ([Dixon et al.
2015](#references))
and an example of output using the NCAR Hybrid method is also shown
(right image).

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Ncar_hybrid.png" title="Ncar_hybrid.png" width="400"
alt="Ncar_hybrid.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rhybrid_2.png" title="Rate_rhybrid_2.png" width="600"
alt="Rate_rhybrid_2.png" />

###### **NCAR Weighted-PID**

The NCAR Weighted-PID method applies some of the aforementioned
precipitation rate equations to different PID categories, which are
weighted by the interest values assigned by the PID algorithm. The
method is described in the logical decision tree below ([Dixon et al.
2015](#references))
and an example of the NCAR Weighted-PID method is also shown (right
image).

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Pid_weighted.png" title="Pid_weighted.png" width="400"
alt="Pid_weighted.png" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rpid.png" title="Rate_rpid.png" width="600"
alt="Rate_rpid.png" />

###### **CSU HIDRO**

Like the NCAR Hybrid method, the CSU HIDRO method applies the
aforementioned precipitation rate equations to different PID categories.
The method is described in the logical decision tree below ([Cifelli et
al. 2011](#references))
and an example of the CSU HIDRO method is also shown (right image).

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Hidro_hybrid.jpg" title="Hidro_hybrid.jpg" width="550"
alt="Hidro_hybrid.jpg" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rhidro.png" title="Rate_rhidro.png" width="600"
alt="Rate_rhidro.png" />

###### **Bringi**

Like the NCAR Hybrid method, the Bringi method applies the
aforementioned precipitation rate equations to different PID categories.
The method is described in the logical decision tree below ([Bringi et
al. 2009](#references)) and an example of the Bringi method is also shown (right image). We note that the equations mentioned in the linked citation were optimized for a C-band radar.

<img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Bringi_hybrid.gif" title="Bringi_hybrid.gif" width="500"
alt="Bringi_hybrid.gif" /><img src="https://raw.githubusercontent.com/NCAR/lrose-docs/refs/heads/master/images/wiki_files/Rate_rbringi.png" title="Rate_rbringi.png" width="600"
alt="Rate_rbringi.png" />

##### **References**

Berkowitz, D. S., J. A Schultz, S. Vasiloff, K.L. Elmore, C.D. Payne and
J.B. Boettcher, 2013: Status of Dual Pol QPE in the WSR-88D Network. AMS
27th conference on hydrology, Austin, Texas, 2.2.
[Link](https://ams.confex.com/ams/93Annual/webprogram/Paper221525.html)

Brandes, E. A., G. Zhang, and J. Vivekanandan, 2002: Experiments in
rainfall estimation with a polarimetric radar in a subtropical
environment. J. Appl. Meteor., 41, 674–685.
[Link](https://doi.org/10.1175/1520-0450(2002)041%3C0674:EIREWA%3E2.0.CO;2)

Bringi, V. N., and V. Chandrasekar, 2001: Polarimetric Doppler Weather
Radar. Principles and Applications. Cambridge University Press, 636 pp.
[Book](https://doi.org/10.1017/CBO9780511541094)

Bringi, V. N., Williams, C. R., Thurai, M., & May, P. T. (2009). Using
Dual-Polarized Radar and Dual-Frequency Profiler for DSD
Characterization: A Case Study from Darwin, Australia, Journal of
Atmospheric and Oceanic Technology, 26(10), 2107-2122.
[Link](https://doi.org/10.1175/2009JTECHA1258.1)

Cifelli, R., Chandrasekar, V., Lim, S., Kennedy, P. C., Wang, Y., &
Rutledge, S. A. (2011). A New Dual-Polarization Radar Rainfall
Algorithm: Application in Colorado Precipitation Events, Journal of
Atmospheric and Oceanic Technology, 28(3), 352-364.
[Link](https://doi.org/10.1175/2010JTECHA1488.1)

Dixon, M. J., J. W. Wilson, T. M. Weckwerth, D. Albo, and E. J.
Thompson, 2015: A dual-polarization QPE method based on the NCAR
particle ID algorithm: Description and preliminary results. 37th Conf.
on Radar Meteorology, Norman, OK, Amer. Meteor. Soc., 9A.1.
[Link](https://ams.confex.com/ams/37RADAR/webprogram/Paper275705.html)

Ryzhkov, A. V., Giangrande, S. E., & Schuur, T. J. (2005). Rainfall
Estimation with a Polarimetric Prototype of WSR-88D, Journal of Applied
Meteorology, 44(4), 502-515. [Link](https://doi.org/10.1175/JAM2213.1)

Zrnić, D. S., and A. Ryzhkov. 1996. Advantages of rain measurements
using specific differential phase. J. Atmos. Oceanic Technol.
13:454–464.
[Link](https://doi.org/10.1175/1520-0426(1996)013%3C0454:AORMUS%3E2.0.CO;2)