### **Overview**

Attenuation of $`Z_H`$ ($`A_H`$) and differential attenuation of
$`Z_{DR}`$ ($`A_{DP}`$) occur whenever scattering occurs, but the
effects are most noticeable for radars with shorter wavelengths and when
precipitation is intense. In the LROSE applications, attenuation and
differential attenuation are both estimated from $`K_{DP}`$. The
attenuation-corrected fields can be used by both RadxPid and RadxRate.

##### **Background**

Attenuation occurs due to absorption and scattering by particles in the
radar volume and in Rayleigh-scattering regimes, the attenuation is
proportional to the liquid water content and can be shown to be nearly
linearly related to $`K_{DP}`$ for radar frequencies between 5-19 GHz
([Bringi and Chandrasekar
2001](http://wiki.lrose.net/index.php/Estimating_Attenuation#References)).
Simulations using gamma-shaped drop size distributions show power law
relationships between attenuation and $`K_{DP}`$. These relationships
take the form of $`A_H=\alpha K_{DP}^{b}`$ and
$`A_{DP}=\beta K_{DP}^{b}`$ for attenuation and differential
attenuation, respectively. The coefficients $`\alpha`$, $`\beta`$, and
$`b`$ vary based on radar wavelength.

##### **Attenuation Correction in LROSE**

The default setting in LROSE is to used the temperature-averaged
coefficients detailed in Table 7.1 (page 494) of [Bringi and
Chandrasekar
(2001)](http://wiki.lrose.net/index.php/Estimating_Attenuation#References)
based on the radar wavelength.

The default coefficients can be overwritten in the $`K_{DP}`$-specific
[parameter
file](http://wiki.lrose.net/index.php/RadxKdp#2.29_.5Bmath.5D.5Cdisplaystyle.7B_K_.7BDP.7D_.7D.5B.2Fmath.5D-specific_parameter_file),
by setting *KDP_specify_coefficients_for_attenuation_correction = TRUE*.
The coefficients can then be specified in
*KDP_dbz_attenuation_coefficient*, *KDP_dbz_attenuation_exponent*,
*KDP_zdr_attenuation_coefficient*, and *KDP_zdr_attenuation_exponent*.

The specific usage of attenuation-corrected $`Z_H`$ and $`Z_{DR}`$
depends on the LROSE application.

###### **RadxKdp**

If you are running RadxKdp, the attenuation-corrected fields can be
saved to the output files by adding them to *output_fields* in the
'Specifying Output Fields' section in the main $`K_{DP}`$ [parameter
file](http://wiki.lrose.net/index.php/RadxKdp#1.29_Main_parameter_file).

The coefficients will be specified according to
*KDP_specify_coefficients_for_attenuation_correction* as described above
in the $`K_{DP}`$-specific [RadxKdp parameter
file](http://wiki.lrose.net/index.php/RadxKdp#2.29_KDP-specific_parameter_file).

###### **RadxPid**

If you are running RadxPid, which estimates $`K_{DP}`$ first, the
attenuation-corrected fields can be used to determine the PID by setting
*PID_use_attenuation_corrected_fields = TRUE* in the main PID [parameter
file](http://wiki.lrose.net/index.php/RadxPid#1.29_Main_parameter_file).

The coefficients will be specified according to
*KDP_specify_coefficients_for_attenuation_correction* as described above
in the $`K_{DP}`$-specific [RadxPid parameter
file](http://wiki.lrose.net/index.php/RadxPid#2.29_KDP-specific_parameter_file).

###### **RadxRate**

If you are running RadxRate, which estimates $`K_{DP}`$ and then
determines the PID first, the attenuation-corrected fields can be used
to determine the PID by setting *PID_use_attenuation_corrected_fields =
TRUE* and in the QPE equations by setting
*RATE_use_attenuation_corrected_fields = TRUE* in the main Rate
[parameter
file](http://wiki.lrose.net/index.php/RadxRate#1.29_Main_parameter_file).

The coefficients will be specified according to
*KDP_specify_coefficients_for_attenuation_correction* as described above
in the $`K_{DP}`$-specific [RadxRate parameter
file](http://wiki.lrose.net/index.php/RadxRate#2.29_KDP-specific_parameter_file).

##### **References**

Bringi, V. N., and V. Chandrasekar, 2001: Polarimetric Doppler Weather
Radar. Principles and Applications. Cambridge University Press, 636 pp.
[Book](https://doi.org/10.1017/CBO9780511541094)