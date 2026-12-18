"""Main sequence for the short, leakage, and resistance checks."""

from nipcbatt.pcbatt_automation.pre_power_up_tests.leakage_detection_test import leakage_check_test
from nipcbatt.pcbatt_automation.pre_power_up_tests.rail_resistance_characterization_test import resistance_check_test
from nipcbatt.pcbatt_automation.pre_power_up_tests.short_detection_test import short_check_test


############# SETUP ###################
# Import the simulated hardware to NI Max for running the example
# Configure NI-DCPower resources before running this sequence.
"""Connect NI-DCPower instruments with resource names 'PPS1' and 'SMU1',
    each exposing channel 0, or update the resource_name arguments below.
    'Hardware Config.ini' contains DAQmx configuration only and does not
    define the NI-DCPower resources required by this sequence."""
    
############# MAIN ####################
short_check_result = short_check_test(resource_name="PPS1/0")
print(
	f"Short Check Result: {short_check_result['current_a']} A, "
	f"{short_check_result['classification']}"
)

leakage_check_result = leakage_check_test(resource_name="SMU1/0")
print(
	f"Leakage Check Result: {leakage_check_result['current_a']} A, "
	f"{leakage_check_result['classification']}"
)

resistance_check_result = resistance_check_test(resource_name="SMU1/0")
print(
	f"Resistance Check Result: {resistance_check_result['resistance_ohms']} Ohm, "
	f"{resistance_check_result['classification']}"
)

######## CLEAN UP #####################
# Each test wrapper closes its session in a finally block.
