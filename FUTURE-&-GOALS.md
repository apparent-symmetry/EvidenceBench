### Future Testing



The long-term objective of this benchmark is to develop difficult and controlled visual-reasoning experiments while studying how changes to prompts and evidence can affect model performance.
Potential future benchmark tasks with Cardinal include:

- **Dummy Modules:** Creating patches containing functionally useless modules that are nevertheless connected to other components. The model must distinguish meaningful functional components from deliberate distractions.
- **Signal-Tracing Puzzles:** Using routes based on signal type and requiring models to follow a specified number of modules before changing signal types and continuing along a different route. Potential signal categories include: Audio, Modulation, Gate, Trigger, Clock, Effect, and Voltage, while mixing and matching multiple signal types as the path gets longer. The objective would ideally be to determine whether models can follow strict traversal constraints through a technical graph.
- **Constrained Traversal:** Using specific cable colors and spatial traversal rules, independent of signal type. For example, a model might be instructed to follow only red or green cables from a specified source module while progressing through increasingly obstructed or dense cable regions, testing how many modules each model can follow the path through.
- **State-Change Reasoning:** Provide visual evidence of a dense patch, modify one or more connections, and ask the model to identify what changed. Complexity could then be increased by changing the number, location, and visual prominence of modifications as well as the opacity of cables.
- **Destination Identification:** Provide a source or destination jack and ask the model to determine where its signal ultimately terminates or where it ultimately started from. The length and complexity of the path can be progressively increased.
- **Parameter and Knob Reading:** Asking models to determine knob positions pretty much guarentees that the models are going to have a bad day. Evaluate how accurately models can determine parameter values from visual evidence. A further difficulty layer can introduce partially transparent cables crossing over knobs, progressively obscuring the underlying control knob. Different cable colors, opacity levels, knob sizes, and module layouts can then be tested to determine which visual conditions produce the greatest degradation in accuracy.

I also have some ideas that I want to dive into with other music applications, most notably with AUDULUS 4, as the nesting modules and the ability to create your own modules from scratch opens up an entire universe of potential testing points. 



### Long-Term Goal



The goal of EvidenceBench is not simply to determine whether an AI model can process an image. The larger objective is to develop controlled multimodal benchmarks that examine how reliably AI systems can:

* Perceive complex technical visual evidence.
* Maintain accurate representations of spatial relationships.
* Reason over those representations.
* Distinguish evidence from inference.
* Calibrate uncertainty when evidence is insufficient.
* Revise conclusions when new evidence becomes available.
* Troubleshoot complex technical systems without inventing unsupported information.

Ultimately, the project seeks to identify the point at which multimodal systems stop reliably converting visual evidence into correct technical reasoning. It also seeks to characterize the failures that occur at that boundary and determine how those failures can be influenced by seemingly minor changes in:

* Prompt wording
* Evidence presentation
* Image quality
* Visual complexity
* Evidence selection
* Structured documentation
* Multi-turn interaction

A secondary question is whether existing AI evaluation approaches adequately capture performance in highly specialized technical domains. Modular synthesis provides the initial environment because it combines structured systems, visual topology, technical semantics, signal routing, and dense graphical information in a way that can be deliberately controlled. The broader objective is to determine whether specialized technical environments can expose forms of multimodal reasoning failure that may be difficult to observe in conventional visual benchmarks.

If you have an idea for a benchmark that uses an audio environment as the testing grounds and would like to document, evaluate, and contribute, please contact me or write an Issue ticket. I'd love to hear about it, even if you don't want to be the one to perform the test or write up the evaluations, and would just like to share the idea. All contributors will be credited, and links to their GitHub pages will be listed.