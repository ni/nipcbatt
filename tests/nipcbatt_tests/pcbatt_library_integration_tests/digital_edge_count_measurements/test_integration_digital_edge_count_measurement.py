"""This module provides test of integration of DigitalEdgeCountMeasurementUsingSoftwareTimer
   and DigitalEdgeCountMeasurementUsingHardwareTimer."""  # noqa: D205, D209, D415, W505 - 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (349 > 100 characters) (auto-generated noqa)

import importlib.metadata
import logging
import sys
import unittest
from unittest import mock

import nidaqmx
import nidaqmx.constants
from varname import nameof

import nipcbatt
from nipcbatt import daq


class TestIntegrationDigitalEdgeCountMeasurement(unittest.TestCase):
    """Defines a test fixture that checks the integration of
    `DigitalEdgeCountMeasurementUsingHardwareTimer` and
    'DigitalEdgeCountMeasurementUsingSoftwareTimer' classes.

    Args:
        unittest.TestCase: Base class from which this class inherits.
    """  # noqa: D205, D415, W505 - 1 blank line required between summary line and description (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (206 > 100 characters) (auto-generated noqa)

    def setUp(self):
        # The hardware timer keeps its tasks as class attributes shared by every test, so each
        # test gets fresh ones that are closed afterwards.
        for task_name in ("counter_task", "timer_task"):
            task = nidaqmx.Task()
            self.enterContext(
                mock.patch.object(daq.DigitalEdgeCountMeasurementUsingHardwareTimer, task_name, task)
            )
            self.addCleanup(task.close)

    def tearDown(self):
        pass

    @classmethod
    def setUpClass(cls):
        print("Setup test fixture")
        logging.basicConfig(stream=sys.stderr, level=logging.DEBUG)
        logging.debug("python version = %s", str(sys.version))
        logging.debug("python path = %s", sys.executable)

        used_nidaqmx_version = importlib.metadata.version("nidaqmx")
        logging.debug("%s = %s", nameof(used_nidaqmx_version), used_nidaqmx_version)

    @classmethod
    def tearDownClass(cls):
        print("Teardown fixture")

    # Hardware timer
    def test_integration_test_digital_edge_count_measurement_using_hardware_timer_channel_expression_empty(
        self,
    ):
        """Integration test ensuring that if channel expression is empty then
        initialize() catches the error"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (411 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingHardwareTimer() as measurement:
            with self.assertRaises(ValueError):
                measurement.initialize(
                    measurement_channel_expression="",
                    measurement_input_terminal_name="/Simulated_TS1_Core/PFI6",
                    timer_channel_expression="Simulated_TS1_Core/ctr2",
                )

            measurement.close()

    def test_integration_test_digital_edge_count_measurement_using_hardware_timer_channel_expression_is_none(
        self,
    ):
        """Integration test ensuring that if channel expression is None then
        initialize() catches the error"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (411 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingHardwareTimer() as measurement:
            with self.assertRaises(ValueError):
                measurement.initialize(
                    measurement_channel_expression=None,
                    measurement_input_terminal_name="/Simulated_TS1_Core/PFI6",
                    timer_channel_expression="Simulated_TS1_Core/ctr2",
                )

            measurement.close()

    def test_integration_test_digital_edge_count_measurement_using_hardware_timer_input_terminal_empty(
        self,
    ):
        """Integration test ensuring that if measurement_input_terminal_name is empty then
        initialize() catches the error"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (411 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingHardwareTimer() as measurement:
            with self.assertRaises(ValueError):
                measurement.initialize(
                    measurement_channel_expression="Simulated_TS1_Core/ctr1",
                    measurement_input_terminal_name="",
                    timer_channel_expression="Simulated_TS1_Core/ctr2",
                )

            measurement.close()

    def test_integration_test_digital_edge_count_measurement_using_hardware_timer_input_terminal_is_none(
        self,
    ):
        """Integration test ensuring that if measurement_input_terminal_name is None then
        initialize() catches the error"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (411 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingHardwareTimer() as measurement:
            with self.assertRaises(ValueError):
                measurement.initialize(
                    measurement_channel_expression="Simulated_TS1_Core/ctr1",
                    measurement_input_terminal_name=None,
                    timer_channel_expression="Simulated_TS1_Core/ctr2",
                )

            measurement.close()

    def test_integration_test_digital_edge_count_measurement_using_hardware_timer_timer_channel_expression_empty(
        self,
    ):
        """Integration test ensuring that if timer channel expression is empty then
        initialize() catches the error"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (411 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingHardwareTimer() as measurement:
            with self.assertRaises(ValueError):
                measurement.initialize(
                    measurement_channel_expression="Simulated_TS1_Core/ctr1",
                    measurement_input_terminal_name="/Simulated_TS1_Core/PFI6",
                    timer_channel_expression="",
                )

            measurement.close()

    def test_integration_test_digital_edge_count_measurement_using_hardware_timer_timer_channel_expression_is_none(
        self,
    ):
        """Integration test ensuring that if channel expression is None then
        initialize() catches the error"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (411 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingHardwareTimer() as measurement:
            with self.assertRaises(ValueError):
                measurement.initialize(
                    measurement_channel_expression="Simulated_TS1_Core/ctr1",
                    measurement_input_terminal_name="/Simulated_TS1_Core/PFI6",
                    timer_channel_expression=None,
                )

            measurement.close()

    def test_integration_test_digital_edge_count_measurement_using_hardware_timer_configure_only(
        self,
    ):
        """Integration test of
        daq.pcbatt_library.digital_edge_count_measurements.test_digital_edge_count_measurement_using_hardware_timer.
        DigitalEdgeCountMeasurementUsingHardwareTimer with MeasurementExecutionType.CONFIGURE_ONLY
        """  # noqa: D202, D205, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (287 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingHardwareTimer() as measurement:
            measurement.initialize(
                measurement_channel_expression="Simulated_TS1_Core/ctr0",
                measurement_input_terminal_name="/Simulated_TS1_Core/PFI0",
                timer_channel_expression="Simulated_TS1_Core/ctr2",
            )

            counter_channel_parameters = (
                daq.DigitalEdgeCountMeasurementCounterChannelParameters(
                    edge_type=nidaqmx.constants.Edge.FALLING,
                )
            )
            timing_parameters = daq.DigitalEdgeCountMeasurementTimingParameters(
                edge_counting_duration=0.005,
            )
            trigger_parameters = nipcbatt.DigitalStartTriggerParameters(
                trigger_select=nipcbatt.StartTriggerType.DIGITAL_TRIGGER,
                digital_start_trigger_source="/Simulated_TS1_Core/PFI6",
                digital_start_trigger_edge=nidaqmx.constants.Edge.RISING,
            )
            configuration = daq.DigitalEdgeCountHardwareTimerConfiguration(
                measurement_options=nipcbatt.MeasurementOptions(
                    execution_option=nipcbatt.MeasurementExecutionType.CONFIGURE_ONLY,
                    measurement_analysis_requirement=(
                        nipcbatt.MeasurementAnalysisRequirement.SKIP_ANALYSIS
                    ),
                ),
                counter_channel_parameters=counter_channel_parameters,
                timing_parameters=timing_parameters,
                trigger_parameters=trigger_parameters,
            )
            results = measurement.configure_and_measure(configuration=configuration)
            measurement.close()

            print(f"parameters = {configuration}")
            print(f"results = {results}")
            self.assertIs(None, results)

    def test_integration_test_digital_edge_count_measurement_using_hardware_timer_configure_and_measure(
        self,
    ):
        """Integration test of
        daq.pcbatt_library.digital_edge_count_measurements.test_digital_edge_count_measurement_using_hardware_timer.
        DigitalEdgeCountMeasurementUsingHardwareTimer with MeasurementExecutionType.CONFIGURE_AND_MEASURE
        """  # noqa: D202, D205, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (105 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingHardwareTimer() as measurement:
            measurement.initialize(
                measurement_channel_expression="Simulated_TS1_Core/ctr1",
                measurement_input_terminal_name="/Simulated_TS1_Core/PFI6",
                timer_channel_expression="Simulated_TS1_Core/ctr2",
            )

            counter_channel_parameters = (
                daq.DigitalEdgeCountMeasurementCounterChannelParameters(
                    edge_type=nidaqmx.constants.Edge.FALLING,
                )
            )
            timing_parameters = daq.DigitalEdgeCountMeasurementTimingParameters(
                edge_counting_duration=0.005,
            )
            trigger_parameters = nipcbatt.DigitalStartTriggerParameters(
                trigger_select=nipcbatt.StartTriggerType.DIGITAL_TRIGGER,
                digital_start_trigger_source="/Simulated_TS1_Core/PFI0",
                digital_start_trigger_edge=nidaqmx.constants.Edge.RISING,
            )
            configuration = daq.DigitalEdgeCountHardwareTimerConfiguration(
                measurement_options=nipcbatt.MeasurementOptions(
                    execution_option=nipcbatt.MeasurementExecutionType.CONFIGURE_AND_MEASURE,
                    measurement_analysis_requirement=(
                        nipcbatt.MeasurementAnalysisRequirement.SKIP_ANALYSIS
                    ),
                ),
                counter_channel_parameters=counter_channel_parameters,
                timing_parameters=timing_parameters,
                trigger_parameters=trigger_parameters,
            )
            results = measurement.configure_and_measure(configuration=configuration)
            measurement.close()

            print(f"parameters = {configuration}")
            print(f"results = {results}")
            self.assertIsInstance(results, daq.DigitalEdgeCountMeasurementResultData)

    def test_integration_test_digital_edge_count_measurement_using_hardware_timer_configure_only_and_measure_only(
        self,
    ):
        """Integration test of
        daq.pcbatt_library.digital_edge_count_measurements.test_digital_edge_count_measurement_using_hardware_timer.
        DigitalEdgeCountMeasurementUsingHardwareTimer with MeasurementExecutionType.CONFIGURE_ONLY
        and MeasurementExecutionType.MEASURE_ONLY"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (422 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingHardwareTimer() as measurement:
            measurement.initialize(
                measurement_channel_expression="Simulated_TS1_Core/ctr1",
                measurement_input_terminal_name="/Simulated_TS1_Core/PFI6",
                timer_channel_expression="Simulated_TS1_Core/ctr2",
            )

            counter_channel_parameters = (
                daq.DigitalEdgeCountMeasurementCounterChannelParameters(
                    edge_type=nidaqmx.constants.Edge.FALLING,
                )
            )
            timing_parameters = daq.DigitalEdgeCountMeasurementTimingParameters(
                edge_counting_duration=0.005,
            )
            trigger_parameters = nipcbatt.DigitalStartTriggerParameters(
                trigger_select=nipcbatt.StartTriggerType.DIGITAL_TRIGGER,
                digital_start_trigger_source="/Simulated_TS1_Core/PFI0",
                digital_start_trigger_edge=nidaqmx.constants.Edge.RISING,
            )
            configuration = daq.DigitalEdgeCountHardwareTimerConfiguration(
                measurement_options=nipcbatt.MeasurementOptions(
                    execution_option=nipcbatt.MeasurementExecutionType.CONFIGURE_ONLY,
                    measurement_analysis_requirement=(
                        nipcbatt.MeasurementAnalysisRequirement.SKIP_ANALYSIS
                    ),
                ),
                counter_channel_parameters=counter_channel_parameters,
                timing_parameters=timing_parameters,
                trigger_parameters=trigger_parameters,
            )
            results = measurement.configure_and_measure(configuration=configuration)

            print(
                f"after configuration with MeasurementExecutionType.CONFIGURE_ONLY, results = {results}"
            )
            self.assertIs(None, results)

            configuration = daq.DigitalEdgeCountHardwareTimerConfiguration(
                measurement_options=nipcbatt.MeasurementOptions(
                    execution_option=nipcbatt.MeasurementExecutionType.MEASURE_ONLY,
                    measurement_analysis_requirement=(
                        nipcbatt.MeasurementAnalysisRequirement.SKIP_ANALYSIS
                    ),
                ),
                counter_channel_parameters=counter_channel_parameters,
                timing_parameters=timing_parameters,
                trigger_parameters=trigger_parameters,
            )
            results = measurement.configure_and_measure(configuration=configuration)
            measurement.close()

            print(
                f"after configuration with MeasurementExecutionType.MEASURE_ONLY, results = {results}"
            )
            self.assertIsInstance(results, daq.DigitalEdgeCountMeasurementResultData)

    # Software timer
    def test_integration_test_digital_edge_count_measurement_using_software_timer_channel_expression_empty(
        self,
    ):
        """Integration test ensuring that if channel expression is empty then
        initialize() catches the error"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (411 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingSoftwareTimer() as measurement:

            measurement.close()

    def test_integration_test_digital_edge_count_measurement_using_software_timer_channel_expression_is_none(
        self,
    ):
        """Integration test ensuring that if channel expression is None then
        initialize() catches the error"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (411 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingSoftwareTimer() as measurement:
            with self.assertRaises(ValueError):
                measurement.initialize(
                    measurement_channel_expression=None,
                    measurement_input_terminal_name="/Simulated_TS1_Core/PFI6",
                )

            measurement.close()

    def test_integration_test_digital_edge_count_measurement_using_software_timer_input_terminal_empty(
        self,
    ):
        """Integration test ensuring that if channel expression is empty then
        initialize() catches the error"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (411 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingSoftwareTimer() as measurement:
            with self.assertRaises(ValueError):
                measurement.initialize(
                    measurement_channel_expression="Simulated_TS1_Core/ctr1",
                    measurement_input_terminal_name="",
                )

            measurement.close()

    def test_integration_test_digital_edge_count_measurement_using_software_timer_input_terminal_is_none(
        self,
    ):
        """Integration test ensuring that if channel expression is None then
        initialize() catches the error"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (411 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingSoftwareTimer() as measurement:
            with self.assertRaises(ValueError):
                measurement.initialize(
                    measurement_channel_expression="Simulated_TS1_Core/ctr1",
                    measurement_input_terminal_name=None,
                )

            measurement.close()

    def test_integration_test_digital_edge_count_measurement_using_software_timer_configure_only(
        self,
    ):
        """Integration test of
        daq.pcbatt_library.digital_edge_count_measurements.test_digital_edge_count_measurement_using_software_timer.
        DigitalEdgeCountMeasurementUsingSoftwareTimer with MeasurementExecutionType.CONFIGURE_ONLY
        """  # noqa: D202, D205, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (287 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingSoftwareTimer() as measurement:
            measurement.initialize(
                measurement_channel_expression="Simulated_TS1_Core/ctr1",
                measurement_input_terminal_name="/Simulated_TS1_Core/PFI6",
            )

            counter_channel_parameters = (
                daq.DigitalEdgeCountMeasurementCounterChannelParameters(
                    edge_type=nidaqmx.constants.Edge.FALLING,
                )
            )
            timing_parameters = daq.DigitalEdgeCountMeasurementTimingParameters(
                edge_counting_duration=0.005,
            )
            configuration = daq.DigitalEdgeCountSoftwareTimerConfiguration(
                measurement_options=nipcbatt.MeasurementOptions(
                    execution_option=nipcbatt.MeasurementExecutionType.CONFIGURE_ONLY,
                    measurement_analysis_requirement=(
                        nipcbatt.MeasurementAnalysisRequirement.SKIP_ANALYSIS
                    ),
                ),
                counter_channel_parameters=counter_channel_parameters,
                timing_parameters=timing_parameters,
            )
            results = measurement.configure_and_measure(
                configuration=configuration,
            )
            measurement.close()

            print(f"parameters = {configuration}")
            print(f"results = {results}")
            self.assertIs(None, results)

    def test_integration_test_digital_edge_count_measurement_using_software_timer_configure_and_measure(
        self,
    ):
        """Integration test of
        daq.pcbatt_library.digital_edge_count_measurements.test_digital_edge_count_measurement_using_software_timer.
        DigitalEdgeCountMeasurementUsingSoftwareTimer with MeasurementExecutionType.CONFIGURE_AND_MEASURE
        """  # noqa: D202, D205, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (105 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingSoftwareTimer() as measurement:
            measurement.initialize(
                measurement_channel_expression="Simulated_TS1_Core/ctr1",
                measurement_input_terminal_name="/Simulated_TS1_Core/PFI6",
            )

            counter_channel_parameters = (
                daq.DigitalEdgeCountMeasurementCounterChannelParameters(
                    edge_type=nidaqmx.constants.Edge.FALLING,
                )
            )
            timing_parameters = daq.DigitalEdgeCountMeasurementTimingParameters(
                edge_counting_duration=0.005,
            )
            configuration = daq.DigitalEdgeCountSoftwareTimerConfiguration(
                measurement_options=nipcbatt.MeasurementOptions(
                    execution_option=nipcbatt.MeasurementExecutionType.CONFIGURE_AND_MEASURE,
                    measurement_analysis_requirement=(
                        nipcbatt.MeasurementAnalysisRequirement.SKIP_ANALYSIS
                    ),
                ),
                counter_channel_parameters=counter_channel_parameters,
                timing_parameters=timing_parameters,
            )
            results = measurement.configure_and_measure(configuration=configuration)
            measurement.close()

            print(f"parameters = {configuration}")
            print(f"results = {results}")
            self.assertIsInstance(results, daq.DigitalEdgeCountMeasurementResultData)

    def test_integration_test_digital_edge_count_measurement_using_software_timer_configure_only_and_measure_only(
        self,
    ):
        """Integration test of
        daq.pcbatt_library.digital_edge_count_measurements.test_digital_edge_count_measurement_using_software_timer.
        DigitalEdgeCountMeasurementUsingSoftwareTimer with MeasurementExecutionType.CONFIGURE_ONLY
        and MeasurementExecutionType.MEASURE_ONLY"""  # noqa: D202, D205, D209, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), Multi-line docstring closing quotes should be on a separate line (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (422 > 100 characters) (auto-generated noqa)

        with daq.DigitalEdgeCountMeasurementUsingSoftwareTimer() as measurement:
            measurement.initialize(
                measurement_channel_expression="Simulated_TS1_Core/ctr1",
                measurement_input_terminal_name="/Simulated_TS1_Core/PFI6",
            )
            counter_channel_parameters = (
                daq.DigitalEdgeCountMeasurementCounterChannelParameters(
                    edge_type=nidaqmx.constants.Edge.FALLING,
                )
            )
            timing_parameters = daq.DigitalEdgeCountMeasurementTimingParameters(
                edge_counting_duration=0.005,
            )
            configuration = daq.DigitalEdgeCountSoftwareTimerConfiguration(
                measurement_options=nipcbatt.MeasurementOptions(
                    execution_option=nipcbatt.MeasurementExecutionType.CONFIGURE_ONLY,
                    measurement_analysis_requirement=(
                        nipcbatt.MeasurementAnalysisRequirement.SKIP_ANALYSIS
                    ),
                ),
                counter_channel_parameters=counter_channel_parameters,
                timing_parameters=timing_parameters,
            )
            results = measurement.configure_and_measure(configuration=configuration)

            print(
                f"after configuration with MeasurementExecutionType.CONFIGURE_ONLY, results = {results}"
            )
            self.assertIs(None, results)

            configuration = daq.DigitalEdgeCountSoftwareTimerConfiguration(
                measurement_options=nipcbatt.MeasurementOptions(
                    execution_option=nipcbatt.MeasurementExecutionType.MEASURE_ONLY,
                    measurement_analysis_requirement=(
                        nipcbatt.MeasurementAnalysisRequirement.SKIP_ANALYSIS
                    ),
                ),
                counter_channel_parameters=counter_channel_parameters,
                timing_parameters=timing_parameters,
            )
            results = measurement.configure_and_measure(configuration=configuration)
            measurement.close()

            print(
                f"after configuration with MeasurementExecutionType.MEASURE_ONLY, results = {results}"
            )
            self.assertIsInstance(results, daq.DigitalEdgeCountMeasurementResultData)


if __name__ == "__main__":
    unittest.main()
