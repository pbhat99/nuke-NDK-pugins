"""
Windows Compiled Plugins Initializer

Detects the running Nuke version and adds the matching version subfolder
(e.g. Nuke17.1v2, Nuke16.0v9, Nuke15.2v9) to Nuke's plugin path.
"""
import os
import nuke


def _route_nuke_version():
    os_dir = os.path.dirname(os.path.abspath(__file__))
    major = nuke.NUKE_VERSION_MAJOR
    minor = nuke.NUKE_VERSION_MINOR
    release = getattr(nuke, "NUKE_VERSION_RELEASE", 1)

    candidates = [
        f"Nuke{major}.{minor}v{release}",
        f"Nuke{major}.{minor}",
        f"Nuke{major}",
    ]

    target_dir = None
    for cand in candidates:
        cand_path = os.path.join(os_dir, cand)
        if os.path.isdir(cand_path):
            target_dir = cand_path
            break

    if not target_dir:
        matching_dirs = [
            d for d in os.listdir(os_dir)
            if os.path.isdir(os.path.join(os_dir, d)) and d.lower().startswith(f"nuke{major}.{minor}")
        ]
        if matching_dirs:
            matching_dirs.sort(key=lambda x: ('v' in x, x), reverse=True)
            target_dir = os.path.join(os_dir, matching_dirs[0])
        else:
            for name in sorted(os.listdir(os_dir), reverse=True):
                full_path = os.path.join(os_dir, name)
                if os.path.isdir(full_path) and name.lower().startswith(f"nuke{major}"):
                    target_dir = full_path
                    break

    if target_dir:
        nuke.pluginAddPath(target_dir)
        print(f"[COMPILED] Routed Nuke {major}.{minor}v{release} to: {target_dir}")
    else:
        print(f"[COMPILED] No plugin folder found for Nuke {major}.{minor}v{release} in {os_dir}")


_route_nuke_version()
