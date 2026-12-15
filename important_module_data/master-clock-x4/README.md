# Master Clock x4 port reference

This package separates canonical port identity from panel references and optional source-layout metadata.

## Directory structure

- `masterclockx4.json` — canonical port identity: source identifiers, source indices, Dissector numbers, source-label availability, and functional descriptions.
- `masterclockx4.html` — HTML formatted page entry containing module panel image and input/output list detailing source identifiers, and placement. Mouseover input/output for official naming label. 
- `references/` — user-provided Cardinal 26.02 panel screenshot and its provenance metadata.
- `source_metadata/masterclockx4-widget-coordinates.json` — optional source-code widget positions. These are not canonical identifiers.

## Port numbering

Source indices are zero-based. Dissector port numbers are one-based: `dissector_port_number = source_index + 1`.

The source declares 5 inputs and 33 outputs (38 ports total). Inputs are four External Sync inputs followed by Chain In. Outputs are sixteen Clock outputs, sixteen SYNC TRIGS outputs, followed by Chain Out.

## Source provenance

- Cardinal version: 26.02
- Plugin: mscHack
- Model: `MasterClockx4`
- Pinned plugin revision: `e5c6048071b9e1fc34b4a97072f1966b88235455`
- Source file: `src/MasterClockx4.cpp`
- https://github.com/CardinalModules/mscHack/blob/e5c6048071b9e1fc34b4a97072f1966b88235455/src/MasterClockx4.cpp

## Labels and descriptions

The inspected source declares port identifiers and ordering but does not configure individual port labels for these jacks. Therefore, `source_label` is null where no per-port label is configured. The panel's visible section labels (`SYNC TRIGS`, `CLOCK`, `Chain In`, `Chain Out`) are documented separately from the serialized port identifiers. Functional descriptions identify channel membership and jack position without presenting those descriptions as official source labels.

## Physical arrangement

Each channel's SYNC TRIGS and CLOCK outputs are arranged as 2×2 groups. Source creation order is column-major within each group: top-left, bottom-left, top-right, bottom-right. The panel is naturally read row-major, so the visible Dissector numbers are not sequential across each row. The HTML reference shows both source index and Dissector number.

The screenshot records the visible panel arrangement. Source widget coordinates are retained separately as optional metadata and are not screenshot measurements.