"""
Nuke15.2v9 (WIN) Plugin Path Initializer

Recursively adds all subfolders in this directory to Nuke's plugin path only.
Menu entries are created exclusively by each tool's own menu.py.
"""
import os
import sys
import ctypes
import nuke


def _register_plugin_paths():
    this_dir = os.path.dirname(os.path.abspath(__file__))
    dll_paths = [this_dir]

    for root, dirs, _files in os.walk(this_dir):
        dirs[:] = sorted(d for d in dirs if not d.startswith((".", "_")))
        for d in dirs:
            full_path = os.path.join(root, d)
            nuke.pluginAddPath(full_path)
            if full_path not in sys.path:
                sys.path.append(full_path)
            dll_paths.append(full_path)

    if sys.platform == "win32":
        current_path = os.environ.get("PATH", "")
        prepend = [p for p in dll_paths if p not in current_path]
        if prepend:
            new_path = os.pathsep.join(prepend) + os.pathsep + current_path
            os.environ["PATH"] = new_path
            try:
                ctypes.windll.kernel32.SetEnvironmentVariableW("PATH", new_path)
            except Exception:
                pass
        if hasattr(os, "add_dll_directory"):
            for p in dll_paths:
                try:
                    os.add_dll_directory(p)
                except Exception:
                    pass


_register_plugin_paths()
