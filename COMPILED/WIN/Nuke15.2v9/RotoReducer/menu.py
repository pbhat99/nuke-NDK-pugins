"""
RotoReducer menu.py
Registers compiled RotoReducer nodes under Nodes/Compiled/RotoReducer/<NodeName>.
"""
import os
import nuke

_here = os.path.dirname(os.path.abspath(__file__))
_valid_exts = (".dll", ".so", ".dylib")
_skip_prefixes = ('OpenImageDenoise', 'tbb', 'sycl', 'ur_', 'pi_', 'roto_native')
_nodes = sorted(set(
    os.path.splitext(f)[0]
    for f in os.listdir(_here)
    if os.path.splitext(f)[1].lower() in _valid_exts
    and not os.path.splitext(f)[0].startswith(_skip_prefixes)
))
if _nodes:
    _menu = nuke.menu("Nodes").addMenu("Compiled").addMenu('RotoReducer')
    for _node in _nodes:
        _icon = os.path.join(_here, "icons", f"{_node}.png")
        if os.path.isfile(_icon):
            _menu.addCommand(_node, f"nuke.createNode('{_node}')", icon=_icon)
        else:
            _menu.addCommand(_node, f"nuke.createNode('{_node}')")

try:
    import roto_reducer
    nuke.menu("Properties").addCommand("Roto Reducer...", "roto_reducer.show_dialog()")
except Exception:
    pass
