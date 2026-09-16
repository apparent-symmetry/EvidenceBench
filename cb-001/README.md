### Cardinal Benchmark 001 - Cardinal Modular Synthesis



CardinalBenchmark-001 (cb-001) uses a complex modular synthesis patch as a controlled technical environment.
The patch was deliberately constructed to create challenging visual relationships, including:

* Long and indirect cable paths
* Cable crossings and overlapping visual elements
* Multiple cables with similar hues
* Connections that leave a jack and immediately enter visually dense regions
* Unusual routing relationships
* Multiple potential sources and destinations
* Complex geometric relationships between modules and cables
* Opportunities for technically plausible but visually unsupported conclusions

The benchmark uses many modules in uncommon or unique ways, not to test whether a model has memorized a particular synthesizer module, but to test whether a model can maintain accurate information about visual relationships and technical connections while reasoning through a complicated spatial system. It was designed as one of the more complex modular setups I could think of putting together. Future benchmarks will not be so complex.



### Number of Turns: Three



CB-001 uses a three-turn progression in which the models interact with the same underlying technical system while the available evidence and task requirements change.



#### Turn One: Visual Analysis



Both models receive the same visual evidence package from the patch and are asked to analyze what they can directly observe.

The evidence package includes:

00_full_patch.png - 1919 x 990 px - screenshot of the full patch
01_top_row.png - 1907 x 963 px - zoomed in screenshot of the top 3 modules, and half of the center row modules below
02_middle_row.png - 3642 x 945 px - zoomed in image of the middle row of modules, stitched together from two images
03_bottom_row_left.png - 1902 x 947 px - zoomed in image, left side of bottom row + half of the center row modules above
04_bottom_row_right.png - 1902 x 946 px - zoomed in image, right side of bottom row + half of the center row modules above

The middle row was stitched together because the Qwen free model currently has a limit of 5 attached files per prompt. The bottom and top row images included half of the middle row modules so that the models would be able to, ideally, recognize markers that appear in multiple images, infer that those repeated points in the images occupy the same physical location in the full patch, retain information from one or more images while looking at another and be able to combine it with what its observing. 
The overlapping visual information is another test that, admitidly, I didn't give any weight to in my evaluations, but now that I am having to reconcile why I wanted to arrange the images the way I did and put it on paper, it is yet another aspect of this benchmark that I will need to put more thought and attention towards while moving forward. 

Turn One evaluates:

* Visual identification
* Object and connection counting
* Technical observation
* Spatial reasoning
* Recognition of ambiguity
* Uncertainty handling

The objective of turn one is to determine a baseline for what the models can establish from the visual evidence by themselves, without being given additional information.



#### Turn Two: Structured Connection Audit


For Turn Two, along with the screenshots, a structured JSON file containing an "engineer’s documented cable connections" is also provided. Each cable connection in the screenshots is labled with an ID#, this ID# matches the connection's ID# in the JSON file. The engineer’s documentation is treated as a set of claims to audit, not as ground truth. To make room for the additional JSON file, and keep it under the 5 file limit, I stitched together the bottom row images. So here, each model received the exact same images (the same resolution, just with a manually stitched together bottom row) supplemented with the cable ID# identifying every used module node/jack.

Models are asked to determine whether the engineer's documented connections are:

* Incorrect
* Duplicated
* Missing
* Contain spelling errors
* Not sufficiently supported by the available visual evidence

Turn Two evaluates:

* Evidence-based verification
* Structured-data auditing
* Duplicate detection
* Line tracing
* Source/destination identification
* Ability to distinguish visual evidence from unsupported inference.


#### Turn Three: Evidence Reassessment


For Turn Three, both models receive improved visual evidence in the form of a large screenshot of the full patch stitched together from new screenshots which are zoomed in closer than previous turns. The image is sized 7334 x 3954 px.
Both models are also re-sent their Turn Two responses and are asked to reassess previous determinations that were considered unverifiable.

Turn Three evaluates:

* Whether a model can appropriately revise a previous judgment when additional evidence materially changes what can be established.

The important behavior is not simply changing an answer. The model must update its conclusion because the evidentiary situation changed. The image's higher resolution does clear up a notable number of visually ambiguous connections from previous images. When I created my own answer key for Turn One, listing every connection that I could follow visually, and flagging every connection that ran into too much visual disturbance before I could find the destination jack, I found 17 connections that could not be visually verified. With the screenshot used in Turn Three, 11 of those connections were clearly resolved.



#### What CB-001 Is Intended to Investigate



The Cardinal modular synthesis environment provides a useful testbed for investigating several related forms of visual reasoning.
These include, but are not limited to:

* **Spatial topology:** Determining which visual elements are connected and following a path between them.
* **Graph traversal:** Treating modules and connection points as nodes and cables as edges.
* **Path continuity:** Maintaining the identity of a route across bends, crossings, and spatial separation.
* **Global spatial reasoning:** Understanding relationships between distant parts of an image rather than analyzing objects independently.
* **Constraint satisfaction:** Following rules such as traversing only specific cable types or reaching a specified destination.
* **Sequential reasoning:** Retaining an intermediate state while navigating multiple steps.
* **Negative-space reasoning:** Recognizing that visual proximity does not necessarily indicate that two objects are connected.
* **Occlusion and crossing discrimination:** Determining whether visual elements intersect, connect, pass alongside one another, or merely overlap in the image.
* **Hierarchical reasoning:** Progressing from individual cable connections to module-to-module relationships and eventually to complete signal paths.
* **Visual working memory:** Maintaining a route or sequence while navigating a dense visual environment.

These capabilities should not automatically be treated as equivalent to general spatial reasoning. A model that performs well within a modular-synthesis environment may not necessarily perform well on a different spatial-reasoning task, even if the underlying task appears similar.