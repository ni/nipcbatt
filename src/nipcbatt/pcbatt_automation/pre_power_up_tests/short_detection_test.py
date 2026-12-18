"""Example demonstrates DC-RMS Voltage Measurements by performing short checks on specific test points"""  

import nidcpower

from nipcbatt import dcpower
from nipcbatt.pcbatt_utilities.pcbatt_logger import PcbattLogger

## Setup: Get the physical channels required for the test.

"""Note to run with Hardware: Update Virtual/Physical Channels Info based on 
   NI MAX in the below Initialize Steps"""
   
# Default resource
DEFAULT_RESOURCE_NAME = "PPS1/0"

# Set the default file path to save the acquired waveforms and measurement analysis results.
DEFAULT_FILEPATH = r"C:\Windows\Temp\short_check_results.txt"

# region initialize
############################### INITIALIZATION FUNCTION ############################################

def setup(resource_name=DEFAULT_RESOURCE_NAME):
    """Initialize the PPS used for the short check."""
    instrument = dcpower.DCVoltageSourceAndMeasure()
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
    if write_to_file:
        logger = PcbattLogger(filepath)
        logger.attach(instrument)

    configuration = dcpower.DCVoltageSourceAndMeasureParameters(
        voltage_channel_settings=dcpower.VoltageChannelSettings(
            voltage_level=10.0,
            voltage_level_range=10.0,
            current_limit=0.05,
            current_limit_range=0.05,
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
    current_amps = abs(
        result.measurement_results["raw_measurements"]["Current Measurement (A)"]
    )

    if current_amps < 0.005:
        classification = "Acceptance"
    elif current_amps <= 0.03:
        classification = "Suspect"
    else:
        classification = "Bad"

    return {"current_a": current_amps, "classification": classification}
####################################################################################################
# endregion configure_and_generate

# region close
############################# CLEAN UP FUNCTION: CLOSE ALL TASKS ###################################

# Close all tasks
def cleanup(instrument):
    instrument.close()
####################################################################################################
# endregion close

# region test
############# USE THIS FUNCTION TO CALL THE WHOLE SEQUENCE #########################################
def short_check_test(
    resource_name=DEFAULT_RESOURCE_NAME,
    write_to_file=True,
    filepath=DEFAULT_FILEPATH,
):
    # Run setup function
    instrument = setup(resource_name)
    try:
        # Run main function
        return main(instrument, write_to_file, filepath)
    finally:
        # Run cleanup function
        cleanup(instrument)
####################################################################################################
# endregion test