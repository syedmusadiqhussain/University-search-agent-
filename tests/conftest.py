import signal
import sys
import pytest

# Mock missing signals on Windows for CrewAI
if sys.platform == "win32":
    if not hasattr(signal, "SIGHUP"):
        signal.SIGHUP = 1
    if not hasattr(signal, "SIGTSTP"):
        signal.SIGTSTP = 20
    if not hasattr(signal, "SIGCONT"):
        signal.SIGCONT = 18
