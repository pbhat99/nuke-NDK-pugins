"""
OptiXDenoiser menu.py
Registers OptiXDenoiser under Nodes/Compiled/OptiXDenoiser.
"""
import os
import nuke

_here = os.path.dirname(os.path.abspath(__file__))
_bins = [
    f for f in os.listdir(_here)
    if os.path.splitext(f)[0].lower() == 'optixdenoiser'
    and os.path.splitext(f)[1].lower() in (".dll", ".so", ".dylib")
]
if _bins:
    _compiled = nuke.menu("Nodes").addMenu("Compiled")
    _icon = os.path.join(_here, None) if None else None
    if _icon and os.path.isfile(_icon):
        _compiled.addCommand('OptiXDenoiser', "nuke.createNode('OptiXDenoiser')", icon=_icon)
    else:
        _compiled.addCommand('OptiXDenoiser', "nuke.createNode('OptiXDenoiser')")
