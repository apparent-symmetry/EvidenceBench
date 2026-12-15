# 4Rounds port reference

This package separates canonical port identity from visual references and optional source-layout metadata.

## Directory structure

- `fourrounds.json` — canonical port identity: source identifiers, source indices, Dissector numbers, source-label availability, and functional descriptions.
- `fourrounds.html` — HTML formatted page entry containing module panel image and input/output list detailing source identifiers, and placement. Mouseover input/output for official naming label. 
- `references/` — panel screenshots and `panel-modes.json`, which records the Cardinal version, operating mode, LED appearance, and evidence notes.
- `source_metadata/fourrounds-widget-coordinates.json` — optional source-code widget positions. These are not canonical port identifiers and are not required to interpret screenshots.

## Canonical port numbering

Source indices are zero-based. Dissector port numbers are one-based:

`dissector_port_number = source_index + 1`

## Source provenance

- Cardinal version: 26.02
- Plugin: Stoermelder PackOne
- Model: `FourRounds`
- Pinned plugin revision: `851efdf426b36a77c5099a8286a6e58f46b9d20c`
- Source file: `src/FourRounds.cpp`
- https://github.com/stoermelder/vcvrack-packone/blob/851efdf426b36a77c5099a8286a6e58f46b9d20c/src/FourRounds.cpp

## Evidence policy

Source identifiers, port indices, labels, and descriptions are canonical. The panel images provide visual evidence of physical socket placement and mode-dependent LED appearance. Image dimensions and scaling are not part of port identity.

The source widget coordinates are retained separately as optional metadata. They are source layout values, not screenshot pixel coordinates or physical measurements.

The three supplied mode references are:
- CV / Audio: green LEDs.
- Quantum: white LEDs; used in CB-001.
- Sample and Hold: green LEDs, visually matching CV / Audio.

The two 4Rounds instances in CB-001 should be identified separately in the benchmark instance map while sharing this module-level port definition.