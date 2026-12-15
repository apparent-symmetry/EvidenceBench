# mscHack 16 Channel Mixer Port Reference

This package separates canonical port identity from panel references.

## Files

- `mscHack_mixer-16-4-4.json`: canonical port identity: source identifiers, source indices, Dissector numbers, source-label availability, and functional descriptions.
- `mscHack_mixer-16-4-4.html`: HTML formatted page entry containing module panel image and input/output list detailing source identifiers, and placement. Mouseover input/output for official naming label. 
- `references/mscHack_mixer-16-4-4-panel.png`: supplied Cardinal panel screenshot.

## Port numbering

The source code uses zero-based port indices. Dissector's displayed port numbers are one-based:

`dissector_port_number = source_index + 1`

## Hidden Group input ports

The source creates Group L input slots at indices 16–19 and Group R input slots at indices 40–43. Their panel widgets are explicitly set to invisible. They are real module ports and as such, must remain in the registry.

## Source provenance

Cardinal 26.02 mscHack submodule revision:

`e5c6048071b9e1fc34b4a97072f1966b88235455`

Source files:

- https://github.com/CardinalModules/mscHack/blob/e5c6048071b9e1fc34b4a97072f1966b88235455/src/Mixer_16_4_4.cpp
- https://github.com/CardinalModules/mscHack/blob/e5c6048071b9e1fc34b4a97072f1966b88235455/src/Mixer_x_x_x.hpp

## Evidence status

Port indices and port creation/visibility are source-confirmed. Physical positions and visible panel labels are based on the supplied Cardinal 26.02 screenshot. Functional notes are explicitly tagged by evidence type in the JSON.