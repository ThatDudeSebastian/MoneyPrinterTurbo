"""CAD model library for the explainer videos - one builder per model.

Each builder returns a cad.common.Model. build_models.py checks and exports
them; plans/<name>.json choreographs the explosion. Add a model here and it is
picked up everywhere (build, CI check, --list).
"""
from .appliances import coffee_machine, desk_fan, hair_dryer
from .bearing_planetary import bearing_6205, planetary
from .dental import turbine_handpiece
from .ergometer import ergometer
from .handle_dryer import handle_motor_dryer
from .optics import lens
from .pc import pc_case, pc_fan_120
from .structures import fem_bracket, naca_sections, tm_profiles
from .wheels import wheels

REGISTRY = {                     # name -> builder; the brief each one serves is in its module docstring
    "coffee_machine": coffee_machine,        # 08
    "desk_fan": desk_fan,                    # fan video
    "hair_dryer": hair_dryer,                # 11
    "handle_motor_dryer": handle_motor_dryer,  # 11 - motor in the handle, ring head
    "pc_fan_120": pc_fan_120,                # 09
    "pc_case": pc_case,                      # 09
    "turbine_handpiece": turbine_handpiece,  # 10
    "bearing_6205": bearing_6205,            # 04
    "planetary": planetary,                  # 04
    "ergometer": ergometer,                  # 01
    "tm_profiles": tm_profiles,              # 12
    "fem_bracket": fem_bracket,              # 13
    "naca_sections": naca_sections,          # 06
    "wheels": wheels,                        # 14
    "lens": lens,                            # Leica idea - ILLUSTRATIVE prescription
}
