LROSE procedure to estimate $`K_{DP}`$ from $`\phi_{DP}`$

### **Overview**

$`K_{DP}`$ is estimated from the range derivative of $`\phi_{DP}`$,
which accumulates along a radar beam as it passes through a
precipitating medium. Regions of higher $`K_{DP}`$ correspond to regions
of increased raindrop size and concentration. $`\phi_{DP}`$ must be
pre-processed so that $`K_{DP}`$ is useful.

The LROSE method for estimating $`K_{DP}`$ is based on an updated
version of the technique developed by [Hubbert and Bringi
(1995)](http://wiki.lrose.net/index.php/KDP_estimation#References).

### **Background and Objectives**

As a radar beam propagates through a precipitating medium, the
electromagnetic wave slows down resulting in a phase shift. In radar
volumes where the hydrometeors are not spherical, the phase shifts of
the horizontal and vertical pulses are different. $`\phi_{DP}`$ measures
the difference between these phase shifts. However, $`\phi_{DP}`$
accumulates along the beam, which makes the field difficult to
interpret. Calculating the range derivative of $`\phi_{DP}`$ produces
the $`K_{DP}`$ field, which highlights areas of strong changes in
$`\phi_{DP}`$.

In order to ensure the KDP field is useful, pre-processing of the
$`\phi_{DP}`$ field is necessary. First, $`\phi_{DP}`$ is a noisy field.
We want the $`K_{DP}`$ algorithm to identify regions of substantial
change in $`\phi_{DP}`$. Second, although phase shifts in
Rayleigh-scattering regimes are dominated by changes in the wave
propagation speed, Mie-scattering regimes induce a additional phase
shift component related to backscatter differential phase (or phase
shift on backscatter). That is, where nonspherical hydrometeors are
large compared to the radar wavelength, constructive and destructive
interference in the backscattered signal due to resonance can produce
local phase shifts that aren't directly related to the liquid water
content slowing down the radar beam. Refer to Figure 3 of [Stepanian et
al. (2016)](http://wiki.lrose.net/index.php/KDP_estimation#References)
for a good visualization of Mie-scattering effects. Before $`K_{DP}`$ is
calculated, these two issues need to be accounted for.

**The primary objectives of the LROSE $`K_{DP}`$ computation are:**

- smooth the $`\phi_{DP}`$ profile
- remove local increases in $`\phi_{DP}`$ caused by backscatter
  differential phase

### **Algorithm**

\(1\) unfold $`\phi_{DP}`$.

\(2\) apply a finite impulse response (FIR) filter to unfolded
$`\phi_{DP}`$, a specified number of times, to create 'smoothed
$`\phi_{DP}`$'. This step is similar to Hubbert and Bringi (1995), but
uses fewer iterations.

\(3\) for increasing range, identify peaks in 'smoothed $`\phi_{DP}`$'
which are followed by a minimum. Remove these peaks, by trimming them
down to the minimum that follows. We call the result the 'conditioned
$`\phi_{DP}`$'. This step removes the local increases in $`\phi_{DP}`$
due to backscatter differential phase.

\(4\) apply FIR filter to 'conditioned $`\phi_{DP}`$' a number of times,
to provide further smoothing.

\(5\) Compute $`K_{DP}`$ as the (slope of conditioned $`\phi_{DP}`$ in
range) / 2.0.

#### **Notes**

For these steps, the user can modify the FIR length and the number of
iterations in steps 2 and 4. The number of gates used to calculate
$`K_{DP}`$ are reflectivity-dependent, where the number of gates
decreases from 8 to 4 to 2 where reflectivities surpass thresholds of 20
and 35 dBZ.

### **Self-consistency**

One drawback of this method is that it can over-smooth the $`\phi_{DP}`$
profile and broaden regions of higher $`K_{DP}`$ to radar gates that are
beyond the precipitation causing the phase shift. The self-consistency
method attempts to identify regions where high $`K_{DP}`$ is likely. The
algorithm can estimate $`K_{DP}`$ from Z and ZDR (this estimated
$`K_{DP}`$ will be incorrect and differ from observations). The
synthetic $`K_{DP}`$ is then compared to the measured $`\phi_{DP}`$
change and is then scaled to match the observed values.

### **References**

Hubbert, J. and V.N. Bringi, 1995: An Iterative Filtering Technique for
the Analysis of Copolar Differential Phase and Dual-Frequency Radar
Measurements. J. Atmos. Oceanic Technol., 12, 643–648.
[Link](https://journals.ametsoc.org/doi/pdf/10.1175/1520-0426%281995%29012%3C0643%3AAIFTFT%3E2.0.CO%3B2)

Stepanian, P. M., K. G. Horton, V. M. Melnikov, D. S. Zrnić, and S. A.
Gauthreaux Jr., 2016: Dual-polarization radar products for biological
applications. Ecosphere, 7, e01539.
[Link](https://doi.org/10.1002/ecs2.1539)