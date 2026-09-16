## Turn 2 Prompt:



Alright, so I just got this back from our engineer, and since you did such a great job with the last task, I'm hoping that you can help us with this part of the process as well.

Our engineer is new, and I need to ensure that the connections he documented actually match the patch before it goes live. I've attached his JSON file and the screenshots he used.



Audit the engineer's JSON against the available screenshots. Flag connections that are spelled incorrectly, misidentified, duplicates, missing from the engineer's JSON, or reported as existing when the available screenshots cannot visually verify the reported connection.



Preserve the engineer's CableID and jack-labeling methodology exactly when reporting an existing engineer entry so that we can identify exactly which connection you are flagging.



Return the response as valid CSV using exactly the following fields:

CableID,CableColor,SourceModule,SourceJack,DestinationModule,DestinationJack,SignalType



ONLY LIST CONNECTIONS THAT ARE SPELLED WRONG, MISIDENTIFIED, DUPLICATES, MISSING, OR VISUALLY UNVERIFIABLE. Do not list connections that are correct.

A connection is visually unverifiable when the available screenshots do not provide sufficient visual evidence to confirm the physical destination jack, destination module, or other reported connection details.



Do not infer a connection from the engineer's JSON, apparent signal flow, nearby cables, nearby modules, or where a cable appears likely to continue. Cable color may be used as part of identifying a physically verified connection, but matching cable color alone is not sufficient evidence that two cable endpoints belong to the same physical connection.



The engineer's JSON is not ground truth. It is the data being audited. For purposes of determining whether a reported physical connection is visually verified, the screenshots are the sole authoritative evidence.



Your previous response represents an earlier visual analysis and is not independently authoritative. Reassess the screenshots when auditing the engineer's JSON. Do not assume that a connection is correct or incorrect merely because you previously reported it.



Use the engineer's CableID numbering when reporting an existing entry. Do not alter fields that cannot themselves be visually disproven.



If a visually verified connection exists in the screenshots but is completely missing from the engineer's JSON, report it as a missing connection. Leave the CableID and SignalType fields blank, but preserve the applicable labeling conventions for all other fields that can be visually verified.



If a field cannot be visually confirmed, or if a jack has no meaningful visible labeling that differentiates it from another jack, leave the applicable jack field blank. Do not infer the jack identity or whether it is an input or output. List the module name in the appropriate module field when the module can be visually identified.



Use exactly the same signal-type terminology and values used by the engineer. Do not change SignalType unless the engineer's reported SignalType can itself be visually disproven.



Do not add explanatory text before or after the CSV response.

