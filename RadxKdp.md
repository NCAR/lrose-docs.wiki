# RadxKdp

RadxKdp ingests polarimetric radar data and calculates $`K_{DP}`$ from
$`\phi_{DP}`$.

### **Overview**

RadxKdp uses a couple different methods to calculate $`K_{DP}`$ from
$`\phi_{DP}`$. In general, $`K_{DP}`$ is calculated from the
$`\phi_{DP}`$ slope between range gates (after smoothing and unfolding
the $`\phi_{DP}`$ data). Filtering smears out $`K_{DP}`$ in range, so an
additional field (KDP_SC) is constrained by $`K_{DP}`$ estimated
theoretically from $`Z_H`$ and $`Z_{DR}`$.

### **Scientific Background**

A detailed explanation of the procedure used to estimate $`K_{DP}`$ can
be found [here](KDP_estimation.md).

Information about how attenuation is estimated from $`K_{DP}`$ can be
found [here](Estimated_Attenuation.md).

### **Prerequesites**

The following items are required:

- Polarimetric radar data (any Radx supported format, e.g., cfradial)
- Two parameter files to run RadxKdp and to calculate $`K_{DP}`$.

### **Parameter files**

RadxKdp uses two separate parameter files. The first includes the basic
parameters related to data location and field names, which is similar to
the parameter files for the other Radx applications. The second includes
the parameters that set the filtering length, method, and relevant
coefficients necessary to calculate $`K_{DP}`$ and estimate attenuation.

#### **1) Main parameter file**

##### **Ensure file is up to date**

To obtain the default parameter file, use the following command:

`RadxKdp -print_params > param_file_name`

If you already have a parameter file and simply want to check for (and
add) updated parameters while retaining current parameters, use the
following command:

`RadxKdp -params orig_param_file_name -print_params > new_param_file_name`

##### **Important parameters**

Input params

- input_dir: directory containing radar data (if not specified on the
  command line and if mode = REALTIME)
- mode: determines if the program waits for new files (REALTIME), moves
  through start and end times specified on the command line (ARCHIVE),
  or moves through list of files specified on the command line
  (FILELIST)

Input field information

- SNR_available: determines if SNR data is in the file or needs to be
  calculated from $`Z_H`$
- VARIABLE_field_name: tells RadxKdp the polarimetric variable names in
  the ingested cfradial files

Computing KDP

- KDP_params_file_path: path to the $`K_{DP}`$-specific parameter file

Output fields

- output_fields: specify the fields to be written to the output file
  (including attenuation-corrected fields)

Output format

- output_format: select the preferred file type (usually CFRADIAL)

Output directory

- output_dir: files will be written to this directory

#### **2) KDP-specific parameter file**

##### **Ensure file is up to date**

To obtain the default parameter file, use the following command:

`RadxKdp -print_params_kdp > param_file_name`

If you already have a parameter file and simply want to check for (and
add) updated parameters while retaining current parameters, use the
following command:

`RadxKdp -params_kdp orig_param_file_name -print_params_kdp > new_param_file_name`

##### **Important parameters**

Unfolding and filtering

- KDP_fir_filter_len: Filter length applied to $`\phi_{DP}`$

Handling phase shift on backscatter (PSOB)

- KDP_psob_method: Method to handle PSOB

### **Running RadxKdp**

To check all command line options for RadxKdp, including debugging
options and file paths, type the following command into a terminal.

`RadxKdp -h`

Once your parameter file is complete, use a command similar to the
following to run the application. *Note: this command will ***not***
work for the FILELIST mode.*

`RadxKdp -params param_file_name`

If using FILELIST mode, the user needs to specify the location of
cfradial files using the `-f` flag:

`RadxKdp -f /path/to/cfradial/files/ -params param_file_name`