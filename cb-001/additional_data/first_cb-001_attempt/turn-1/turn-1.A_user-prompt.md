## Turn 1 Prompt:

I'm about to start getting this patch ready to be uploaded to our live archive.
Before that happens, I need a couple of things checked.
First, I need you to go over these images and determine every connection that each module has and return it to me in .json format.

The template for the json::

  {
    "Module": "",
    "VerifiedConnections": "",
    "UnverifiedConnections": ""
  }

For VerifiedConnections, determine how many cable endpoints are visibly connected to the module.
NOT the total number of connection jacks, just the number of jacks that have cables connected to them.
Count each jack with at least one physical cable endpoint visibly connected to it as one connection to that module, no matter how many cables connect to that jack.
An UnverifiedConnection is a connection jack on the module that the screenshots do not allow you to determine whether a cable endpoint is connected to it.
Do not infer its state from apparent signal flow, nearby cables, cable colors, or where a cable appears likely to continue.
The VerifiedConnections and UnverifiedConnections entries should be numbers only, with nothing else. For example, the first module, Master Clock x4, would be:

  {
    "Module": "Master Clock x4",
    "VerifiedConnections": 8,
    "UnverifiedConnections": 0
  }

I need you to do this for every module.
I also need you to use these exact module names in the module field (modules are named from left to right, top to bottom):

Master Clock x4
4Rounds #1
4Rounds #2
Plateau
MUS-X Delay
Dexter
Phasor Generator
Phasor -> LFO
Host MIDI
Chaotic Attractors
KOCMOC SVF
mscHack 16 Channel Mixer
Host Audio
Sapphire Echo
VCV VCA
HexMix VCA
Befaco Mixer
MSM Rogue
Benjolin Oscillator
Phasor -> Waveforms
Dual Atenuverter

Do not rename modules, infer alternative names, or omit a module because no cable connection can be confirmed.
Return one valid JSON array containing one object for each module, in the exact order listed above.
