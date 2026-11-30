"""Provides a set of function helpers for native interop usage."""

import os
import platform
from ctypes import CDLL
from pathlib import Path

from varname import nameof

from nipcbatt.pcbatt_analysis._pcbatt_analysis_internal import _analysis_library_interop
from nipcbatt.pcbatt_analysis.analysis_library_exceptions import (
    PCBATTAnalysisLoadNativeLibraryFailedException,
)
from nipcbatt.pcbatt_analysis.analysis_library_messages import (
    AnalysisLibraryExceptionMessage,
)


_ENTRY_POINT_DLL_NAME = "NI.PCBATT.InteropApi.dll"

_REQUIRED_DLL_NAMES = (
    _ENTRY_POINT_DLL_NAME,
    "NI.PCBATT.Analysis.LabVIEW.dll",
    "NI.LabVIEW.BasicDcRms.dll",
    "NI.LabVIEW.AmplitudeAndLevels.dll",
    "NI.LabVIEW.PulseMeasurements.dll",
    "NI.LabVIEW.FFTSpectrumAmplitudePhase.dll",
    "NI.LabVIEW.ExtractMultipleToneInformation.dll",
)


def load_interop_api_library_entries() -> CDLL:
    """Loads content of 'NI.PCBATT.InteropApi.dll' into a CDLL object
       that can be used to perform dynamic function invokation.
       The DLL files are provided by the 'nipcbatt-analysis' package.

    Raises:
        PCBATTAnalysisLoadNativeLibraryFailedException:
        occurs when loading interop api entries fails for some reason.
    """  # noqa: D202, D205, D415, W505 - No blank lines allowed after function docstring (auto-generated noqa), 1 blank line required between summary line and description (auto-generated noqa), First line should end with a period, question mark, or exclamation point (auto-generated noqa), doc line too long (283 > 100 characters) (auto-generated noqa)

    try:
        import nipcbatt_analysis
    except ImportError as e:
        raise PCBATTAnalysisLoadNativeLibraryFailedException(
            message=f"{AnalysisLibraryExceptionMessage.NATIVE_LIBRARY_PACKAGE_IS_MISSING}: "
            + "'nipcbatt-analysis'"
        ) from e

    # The 'nipcbatt-analysis' package ships its DLLs in a platform folder next to its __init__.py
    native_libraries_dir = Path(nipcbatt_analysis.__file__).parent / (
        "win32" if platform.architecture()[0] == "32bit" else "win_amd64"
    )
    entry_point_dll_path = str(native_libraries_dir / _ENTRY_POINT_DLL_NAME)
    required_dlls_paths = [str(native_libraries_dir / name) for name in _REQUIRED_DLL_NAMES]

    required_dlls_files_names = ", ".join(
        map(lambda file_path: f"'{os.path.basename(file_path)}'", required_dlls_paths)
    )

    # Check existence of dll files
    if any(map(lambda dll_path: not os.path.exists(dll_path), required_dlls_paths)):
        raise PCBATTAnalysisLoadNativeLibraryFailedException(
            message=f"{AnalysisLibraryExceptionMessage.NATIVE_LIBRARY_IS_MISSING}: "
            + f"{nameof(required_dlls_paths)} = {required_dlls_paths}"
            + os.linesep
            + os.linesep
            + f"{nameof(required_dlls_files_names)} = {required_dlls_files_names}"
        )

    dll_entries = _analysis_library_interop.load_windows_shared_library_entries(
        entry_point_dll_path
    )

    return dll_entries
