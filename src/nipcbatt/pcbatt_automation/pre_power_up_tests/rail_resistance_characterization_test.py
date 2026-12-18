"""Example demonstrates DC-RMS Voltage Measurements by performing resistance checks on specific test points"""  

import nidcpower

from nipcbatt import dcpower
from nipcbatt.pcbatt_utilities.pcbatt_logger import PcbattLogger

## Setup: Get the physical channels required for the test.

"""Note to run with Hardware: Update Virtual/Physical Channels Info based on 
   NI MAX in the below Initialize Steps"""

# Default resource
DEFAULT_RESOURCE_NAME = "SMU1/0"

# Set the default file path to save the acquired waveforms and measurement analysis results.
DEFAULT_FILEPATH = r"C:\Windows\Temp\resistance_check_results.txt"

# region initialize
############################### INITIALIZATION FUNCTION ############################################

def setup(resource_name=DEFAULT_RESOURCE_NAME):
    """Initialize the SMU used for the resistance check."""
    instrument = dcpower.DCCurrentSourceAndMeasure()
    try:
        instrument.initialize(resource_name=resource_name)
    except Exception:
        if instrument.is_session_initialized:
            instrument.session.close()
        raise
    return instrument

####################################################################################################
# endregion initialize

# region configure_and_generate
###################  MAIN TEST FUNCTION : CONFIGURE AND GENERATE/MEASURE ###########################
def main(instrument, write_to_file=True, filepath=DEFAULT_FILEPATH):
	"""Source current, measure resistance, and classify the result."""
	if write_to_file:
		logger = PcbattLogger(file=filepath)
		logger.attach(instrument)

	configuration = dcpower.DCCurrentSourceAndMeasureParameters(
		current_channel_settings=dcpower.CurrentChannelSettings(
			current_level=0.0001,
			current_level_range=0.0001,
			voltage_limit=1.0,
			voltage_limit_range=2.0,
			sensing=nidcpower.Sense.REMOTE,
			enable_output=True,
		),
		execution_settings=dcpower.ExecutionSettings(
			execution_type=dcpower.MeasurementExecutionType.CONFIGURE_SOURCE_AND_MEASURE,
			skip_analysis=False,
		),
		timing_parameters=dcpower.TimingParameters(
			source_delay=0.1,
			aperture_time=0.02,
			transient_response=nidcpower.TransientResponse.NORMAL,
		),
		trigger_parameters=dcpower.TriggerParameters(
			source_trigger_behavior=dcpower.SourceTriggerBehavior.Disable_Source_Trigger,
			start_source_name="",
			export_event=dcpower.ExportEvent.NONE,
			event_signal_to_export=dcpower.EventSignalToExport.Source_Complete_Event,
			output_event_signal_terminal="",
		),
	)

	result = instrument.configure_and_measure(configuration=configuration)
	resistance_ohms = result.measurement_results["raw_measurements"]["Resistance (Ohm)"]

	if 2000 <= resistance_ohms <= 5000:
		classification = "Acceptance"
	elif 50 <= resistance_ohms < 1000:
		classification = "Suspect"
	elif resistance_ohms < 50:
		classification = "Bad"
	else:
		classification = "NA"

	return {"resistance_ohms": resistance_ohms, "classification": classification}
####################################################################################################
# endregion configure_and_generate


# region close
############################# CLEAN UP FUNCTION: CLOSE ALL TASKS ###################################
def cleanup(instrument):
	"""Close the SMU session."""
	instrument.close()
####################################################################################################
# endregion close

# region test
############# USE THIS FUNCTION TO CALL THE WHOLE SEQUENCE #########################################
def resistance_check_test(
	resource_name=DEFAULT_RESOURCE_NAME,
	write_to_file=True,
	filepath=DEFAULT_FILEPATH,
):
	"""Run setup, measurement, and cleanup for the resistance check."""
	instrument = setup(resource_name)
	try:
		return main(instrument, write_to_file, filepath)
	finally:
		cleanup(instrument)
####################################################################################################
# endregion test
