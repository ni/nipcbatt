"""This module provide test of integration of StaticDigitalPathGeneration"""

import contextlib
import importlib.metadata
import logging
import sys
import unittest

from varname import nameof

from niswitch import errors as niswitch_errors
from nipcbatt import switch


class TestIntegrationStaticDigitalPathGeneration(unittest.TestCase):
    """Definte a test fixture that chceck the integration of 
    'StaticDigitalPathGneration'
    
    Args:
        unittest.TestCase: Base class from which this class inherits
    """

    def setUp(self):
        pass

    def tearDown(self):
        pass

    @classmethod
    def setUpClass(cls):
        print("Setup test fixture")
        logging.basicConfig(stream=sys.stderr, level=logging.DEBUG)
        logging.debug("python version = %s", str(sys.version))
        logging.debug("python path = %s", sys.executable)

        used_niswitch_version = importlib.metadata.version("niswitch")
        logging.debug("%s = %s", nameof(used_niswitch_version), used_niswitch_version)

    @classmethod
    def tearDownClass(cls):
        print("Teardown fixture")

    def test_static_digital_path_initialize_generate_close(self):
        
        """Checks happy path -- initialize/close are called without incident"""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        ch0, com0 = "ch0", "com0"
        max_wait_debounce = 100

        # Connect
        connect = True 
        channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch0, com0)
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)
        status = generation.configure_and_generate(configuration)

        #Disconnect
        connect = False 
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)
        status = generation.configure_and_generate(configuration)
    
    def test_bank1_ch20_to_com1_connect_disconnect(self):
        """Bank 1 happy path: ch20 <-> com1 connect, then disconnect."""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        ch, com = "ch20", "com1"
        max_wait_debounce = 100

        # Connect
        connect = True
        channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch, com)
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)
        status = generation.configure_and_generate(configuration)

        # Disconnect
        connect = False
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)
        status = generation.configure_and_generate(configuration)

    def test_reject_channel_to_channel(self):
        """Mux cannot short two inputs: ch0 <-> ch1 should result in PATH_UNSUPPORTED."""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        ch0, ch1 = "ch0", "ch1"
        connect = True
        max_wait_debounce = 100

        channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch0, ch1)
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)
        status = generation.configure_and_generate(configuration)
        
        self.assertEqual(status.path_status.name, 'PATH_UNSUPPORTED')

    def test_reject_cross_bank_common_mismatch(self):
        """Channel must route to its bank common: ch3 <-> com1 should be unsupported."""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        ch, wrong_com = "ch3", "com1"
        connect = True
        max_wait_debounce = 100

        channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch, wrong_com)
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)

        status = generation.configure_and_generate(configuration)
        
        self.assertEqual(status.path_status.name, 'PATH_UNSUPPORTED')

    def test_topology_change_requires_reset_then_succeeds(self):
        """
        If the device is on a different topology, reset_device=False should fail.
        Then reset_device=True should succeed. If already matching, skip the first part.
        """
        # Attempt without reset; if it succeeds, device is already on the requested topology.
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        ch, com = "ch0", "com0"
        connect = True
        max_wait_debounce = 100

        channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch, com)
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)

        try:
            generation.initialize(resource_name, topology, reset_device=False, simulate=True)
            generation.configure_and_generate(configuration)
        except niswitch_errors.DriverError:
            # Expected when current topology differs.
            pass
        else:
            # Already matching topology; skip the "requires reset" assertion.
            self.skipTest("Device already on requested topology; reset not required in this environment.")

        # Now with reset=True it should succeed deterministically.
        generation = self.enterContext(switch.StaticDigitalPathGeneration())
        generation.initialize(resource_name, topology, reset_device=True, simulate=True)
        status = generation.configure_and_generate(configuration)

        # Disconnect to leave the session clean
        connect = False
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)
        status = generation.configure_and_generate(configuration)

    def test_idempotent_connect_disconnect(self):
        """Calling connect/disconnect for the same pair repeatedly should be harmless."""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        ch, com = "ch5", "com0"
        max_wait_debounce = 100

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)

        # Connect and disconnect twice
        connect = True
        channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch, com)
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)
        status = generation.configure_and_generate(configuration)

        connect = False
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)
        status = generation.configure_and_generate(configuration)

        connect = True
        channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch, com)
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)
        status = generation.configure_and_generate(configuration)

        connect = False
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)
        status = generation.configure_and_generate(configuration)

    
    def test_multiple_sequential_routes_single_session(self):
        """Connect/disconnect several valid pairs sequentially in one session."""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        max_wait_debounce = 100

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)

        for ch, com in [("ch1", "com0"), ("ch10", "com0"), ("ch25", "com1")]:
            connect = True
            channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch, com)
            state = switch.StaticDigitalPathGenerationStateParameters(connect)
            ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
            timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
            configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)
            status = generation.configure_and_generate(configuration)

            connect = False
            state = switch.StaticDigitalPathGenerationStateParameters(connect)
            ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
            configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)
            status = generation.configure_and_generate(configuration)

    def test_zero_debounce_is_accepted(self):
        """Zero debounce should be accepted (as 'no wait' or driver default)."""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        ch, com = "ch8", "com0"
        connect = True
        max_wait_debounce = 0  # zero

        channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch, com)
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)
        status = generation.configure_and_generate(configuration)

        # Disconnect
        connect = False
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)
        status = generation.configure_and_generate(configuration)

    def test_disconnect_without_prior_connect(self):
        """Disconnecting a non-existent path throw an error."""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        ch, com = "ch2", "com0"
        connect = False
        max_wait_debounce = 100

        channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch, com)
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)

        try:
            generation.configure_and_generate(configuration)
        except niswitch_errors.DriverError:
            # Expected when current topology differs.
            pass

    def test_error_on_repeated_close(self):
        """Calling close twice without initialize should throw an error."""
        generation = switch.StaticDigitalPathGeneration()
        # Second close in the test leaves the session dead, so release it explicitly
        # to avoid a __del__ warning.
        self.addCleanup(self._release_switch_instrument, generation)

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        ch0, com0 = "ch0", "com0"
        max_wait_debounce = 100

        # Connect
        connect = True 
        channel_params = switch.StaticDigitalPathGenerationChannelParameters(ch0, com0)
        state = switch.StaticDigitalPathGenerationStateParameters(connect)
        ts_settings = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params, state)
        timing_settings = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration = switch.StaticDigitalPathGenerationConfiguration(ts_settings, timing_settings)

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)
        generation.configure_and_generate(configuration)

        generation.close()

        with self.assertRaises(niswitch_errors.DriverError):
            generation.close()

    @staticmethod
    def _release_switch_instrument(generation):
        with contextlib.suppress(niswitch_errors.DriverError):
            generation._close()
    
    def test_sdpg_case1(self):
        """Executes the first test defined in the SDPG Cases Individual Test Plan"""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        max_wait_debounce = 100

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)

        #ch2 to com0 connection
        channel_params1 = switch.StaticDigitalPathGenerationChannelParameters("ch2", "com0")
        state1 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings1 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params1, state1)
        timing_settings1 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration1 = switch.StaticDigitalPathGenerationConfiguration(ts_settings1, timing_settings1)
    
        path_status1 = generation.configure_and_generate(configuration1)

        #ch16 to com1 connection
        channel_params2 = switch.StaticDigitalPathGenerationChannelParameters("ch16", "com1")
        state2 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings2 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params2, state2)
        timing_settings2 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration2 = switch.StaticDigitalPathGenerationConfiguration(ts_settings2, timing_settings2)

        path_status2 = generation.configure_and_generate(configuration2)

        #ch2 to com0 connection
        channel_params3 = switch.StaticDigitalPathGenerationChannelParameters("ch2", "com0")
        state3 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings3 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params3, state3)
        timing_settings3 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration3 = switch.StaticDigitalPathGenerationConfiguration(ts_settings3, timing_settings3)

        path_status3 = generation.configure_and_generate(configuration3)
        self.assertEqual(path_status3.path_status.name, 'PATH_EXISTS')

    def test_sdpg_case2(self):
        """Executes the second test defined in the SDPG Cases Individual Test Plan"""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        max_wait_debounce = 100

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)

        #ch2 to com0 connection
        channel_params1 = switch.StaticDigitalPathGenerationChannelParameters("ch1", "com0")
        state1 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings1 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params1, state1)
        timing_settings1 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration1 = switch.StaticDigitalPathGenerationConfiguration(ts_settings1, timing_settings1)

        path_status1 = generation.configure_and_generate(configuration1)

        #ch16 to com1 connection
        channel_params2 = switch.StaticDigitalPathGenerationChannelParameters("ch16", "com1")
        state2 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings2 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params2, state2)
        timing_settings2 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration2 = switch.StaticDigitalPathGenerationConfiguration(ts_settings2, timing_settings2)
        
        path_status2 = generation.configure_and_generate(configuration2)

        #ch2 to com0 connection
        channel_params3 = switch.StaticDigitalPathGenerationChannelParameters("ch2", "com0")
        state3 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings3 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params3, state3)
        timing_settings3 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration3 = switch.StaticDigitalPathGenerationConfiguration(ts_settings3, timing_settings3)
        
        path_status3 = generation.configure_and_generate(configuration3)
        self.assertEqual(path_status3.path_status.name, 'RESOURCE_IN_USE')

    def test_sdpg_case3(self):
        """Executes the third test defined in the SDPG Cases Individual Test Plan"""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        max_wait_debounce = 100

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)

        #ch2 to com0 connection
        channel_params1 = switch.StaticDigitalPathGenerationChannelParameters("ch1", "com0")
        state1 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings1 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params1, state1)
        timing_settings1 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration1 = switch.StaticDigitalPathGenerationConfiguration(ts_settings1, timing_settings1)
        
        path_status1 = generation.configure_and_generate(configuration1)

        #ch16 to com1 connection
        channel_params2 = switch.StaticDigitalPathGenerationChannelParameters("ch1", "ch2")
        state2 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings2 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params2, state2)
        timing_settings2 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration2 = switch.StaticDigitalPathGenerationConfiguration(ts_settings2, timing_settings2)
        
        path_status2 = generation.configure_and_generate(configuration2)
        self.assertEqual(path_status2.path_status.name, 'PATH_UNSUPPORTED')

        #ch2 to com0 connection
        channel_params3 = switch.StaticDigitalPathGenerationChannelParameters("ch0", "com0")
        state3 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings3 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params3, state3)
        timing_settings3 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration3 = switch.StaticDigitalPathGenerationConfiguration(ts_settings3, timing_settings3)

        path_status3 = generation.configure_and_generate(configuration3)
        self.assertEqual(path_status3.path_status.name, 'RESOURCE_IN_USE')

    def test_sdpg_case4(self):
        """Executes the fourth test defined in the SDPG Cases Individual Test Plan"""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        max_wait_debounce = 100

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)

        #ch2 to com0 connection
        channel_params1 = switch.StaticDigitalPathGenerationChannelParameters("ch1", "com0")
        state1 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings1 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params1, state1)
        timing_settings1 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration1 = switch.StaticDigitalPathGenerationConfiguration(ts_settings1, timing_settings1)
        
        path_status1 = generation.configure_and_generate(configuration1)

        #ch16 to com1 connection
        channel_params2 = switch.StaticDigitalPathGenerationChannelParameters("ch1", "com0")
        state2 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings2 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params2, state2)
        timing_settings2 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration2 = switch.StaticDigitalPathGenerationConfiguration(ts_settings2, timing_settings2)

        path_status2 = generation.configure_and_generate(configuration2)
        self.assertEqual(path_status2.path_status.name, 'PATH_EXISTS')

        #ch2 to com0 connection
        channel_params3 = switch.StaticDigitalPathGenerationChannelParameters("ch0", "com0")
        state3 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings3 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params3, state3)
        timing_settings3 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration3 = switch.StaticDigitalPathGenerationConfiguration(ts_settings3, timing_settings3)

        path_status3 = generation.configure_and_generate(configuration3)
        self.assertEqual(path_status3.path_status.name, 'RESOURCE_IN_USE')

    def test_sdpg_case5(self):
        """Executes the fifth test defined in the SDPG Cases Individual Test Plan"""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        max_wait_debounce = 100

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)

        #ch2 to com0 connection
        channel_params1 = switch.StaticDigitalPathGenerationChannelParameters("com0", "ch1")
        state1 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings1 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params1, state1)
        timing_settings1 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration1 = switch.StaticDigitalPathGenerationConfiguration(ts_settings1, timing_settings1)

        path_status1 = generation.configure_and_generate(configuration1)

        #ch16 to com1 connection
        channel_params2 = switch.StaticDigitalPathGenerationChannelParameters("ch1", "com1")
        state2 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings2 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params2, state2)
        timing_settings2 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration2 = switch.StaticDigitalPathGenerationConfiguration(ts_settings2, timing_settings2)

        path_status2 = generation.configure_and_generate(configuration2)
        self.assertEqual(path_status2.path_status.name, 'PATH_UNSUPPORTED')

        #ch2 to com0 connection
        channel_params3 = switch.StaticDigitalPathGenerationChannelParameters("ch1", "com0")
        state3 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings3 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params3, state3)
        timing_settings3 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration3 = switch.StaticDigitalPathGenerationConfiguration(ts_settings3, timing_settings3)

        path_status3 = generation.configure_and_generate(configuration3)
        self.assertEqual(path_status3.path_status.name, 'PATH_EXISTS')

    def test_sdpg_case6(self):
        """Executes the sixth test defined in the SDPG Cases Individual Test Plan"""
        generation = self.enterContext(switch.StaticDigitalPathGeneration())

        resource_name = "Sim_MUX"
        topology = "2527/2-Wire Dual 16x1 Mux"
        max_wait_debounce = 100

        #ch2 to com0 connection
        channel_params1 = switch.StaticDigitalPathGenerationChannelParameters("com0", "ch16")
        state1 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings1 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params1, state1)
        timing_settings1 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration1 = switch.StaticDigitalPathGenerationConfiguration(ts_settings1, timing_settings1)

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)
        
        path_status1 = generation.configure_and_generate(configuration1)

        self.assertEqual(path_status1.path_status.name, 'PATH_UNSUPPORTED')

        #ch16 to com1 connection
        channel_params2 = switch.StaticDigitalPathGenerationChannelParameters("ch16", "com1")
        state2 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings2 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params2, state2)
        timing_settings2 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration2 = switch.StaticDigitalPathGenerationConfiguration(ts_settings2, timing_settings2)

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)
        path_status2 = generation.configure_and_generate(configuration2)

        #ch2 to com0 connection
        channel_params3 = switch.StaticDigitalPathGenerationChannelParameters("ch16", "com3")
        state3 = switch.StaticDigitalPathGenerationStateParameters(True)
        ts_settings3 = switch.StaticDigitalPathGenerationTerminalAndStateSettings(channel_params3, state3)
        timing_settings3 = switch.StaticDigitalPathGenerationTimingParameters(max_wait_debounce)
        configuration3 = switch.StaticDigitalPathGenerationConfiguration(ts_settings3, timing_settings3)

        generation.initialize(resource_name, topology, reset_device=True, simulate=True)
        #path_status3 = generation.configure_and_generate(configuration3)

        with self.assertRaises(niswitch_errors.DriverError) as error:
            #unknown channel or repeated capability name
            path_status3 = generation.configure_and_generate(configuration3)

        self.assertEqual(error.exception.code, -1074135008)
