"""
bamDeVe menu.py
Registers bamDeVe under Nodes/Compiled/bamDeVe.
"""
import os
import nuke

_here = os.path.dirname(os.path.abspath(__file__))
_bins = [
    f for f in os.listdir(_here)
    if os.path.splitext(f)[0].lower() == 'bamdeve'
    and os.path.splitext(f)[1].lower() in (".dll", ".so", ".dylib")
]
if _bins:
    _compiled = nuke.menu("Nodes").addMenu("Compiled")
    _icon = os.path.join(_here, None) if None else None
    if _icon and os.path.isfile(_icon):
        _compiled.addCommand('bamDeVe', "nuke.createNode('bamDeVe')", icon=_icon)
    else:
        _compiled.addCommand('bamDeVe', "nuke.createNode('bamDeVe')")
