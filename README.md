# EvidenceBench



## Reproducible Multimodal AI Visual Evaluation and Reasoning Benchmark Using Cardinal Modular Synthesis Systems



### Project Overview



EvidenceBench is an independent, reproducible framework for evaluating multimodal AI systems with complex technical visual reasoning tasks.
The project explores a specific question:

**Can a multimodal AI system reliably distinguish what is actually supported by visual evidence from what it merely believes to be technically plausible?**

Many multimodal evaluations use relatively clean images, conventional datasets, or tasks that resemble data on which models may already have substantial exposure. EvidenceBench instead uses deliberately constructed technical environments designed to introduce visual ambiguity, dense spatial relationships, long trace paths, overlapping elements, and opportunities for unsupported inference.

The initial benchmark, CardinalBenchmark-001 (cb-001), uses a complex modular synthesis patch created in Cardinal (VCV Rack). The patch provides a controlled environment in which visual information can be made increasingly difficult to interpret while maintaining independently verifiable ground truth.

The benchmark combines multimodal evidence analysis, structured JSON and CSV data, independently constructed ground truth, Python-based comparison and conversion tooling, prompt engineering, hallucination detection, fact checking, reasoning analysis, cross-reference verification, input-quality assessment, visual-bias analysis, and edge-case testing.

EvidenceBench grew out of multimodal AI evaluation work and technical experimentation that I began in March 2026. The project also incorporates experience gained through computer science coursework and professional AI data-curation work, alongside more than 25 years of experience working with music-production and modular-synthesis software including Fruity Loops, Propellerhead Reason, REAPER, SunVox, Cardinal, and numerous VST/VSTi applications.

This repository represents my first independently developed multimodal AI benchmark and the initial public research artifact produced through the EvidenceBench project.



### The Evaluation Problem



A technically knowledgeable model can often infer how a system *should* work.
That does not mean the model can determine how the system *actually works based on the available evidence*.
This distinction is central to EvidenceBench.
When presented with a complex modular synthesis patch, a model may correctly understand the function of a module while incorrectly assuming that a particular cable is connected to a particular jack. Likewise, a model may follow a cable for most of its path but lose track of it when it crosses other cables, enters a visually dense region, or becomes visually similar to other connections.
EvidenceBench therefore evaluates whether models can distinguish between:

* Directly observable information
* Visually verifiable information
* Ambiguous or unverifiable information
* Technically inferred information
* Incorrect conclusions

A model should not receive credit merely because an answer is technically plausible. The available evidence must support the conclusion.



### Benchmark 001 - Cardinal Modular Synthesis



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

The benchmark uses many modules in uncommon or unique ways, not to test whether a model has memorized a particular synthesizer module, but to test whether a model can maintain accurate information about visual relationships and technical connections while reasoning through a complicated spatial system.



### Three-Turn Evaluation



CB-001 uses a three-turn progression in which models interact with the same underlying technical system while the available evidence and task requirements change.



#### Turn 1 - Visual Analysis



Models receive visual evidence from the patch and are asked to analyze what they can directly observe.
This turn evaluates:

* Visual identification
* Object and connection counting
* Technical observation
* Spatial reasoning
* Recognition of ambiguity
* Uncertainty handling

The objective is to determine a baseline for what the model can establish from the visual evidence without being given additional information.



#### Turn 2 - Structured Connection Audit



Models receive visual evidence at the same resolution used in Turn 1, but the evidence is supplemented with labels identifying jacks and cables.
A structured JSON file containing an engineer’s documented cable connections is also provided.
The engineer’s documentation is treated as a set of claims to audit, not as ground truth.
Models are asked to determine whether documented connections are:

* Incorrect
* Duplicated
* Missing
* Contain spelling errors
* Not sufficiently supported by the available visual evidence

This turn evaluates evidence-based verification, structured-data auditing, duplicate detection, line tracing, source/destination identification, and the ability to distinguish visual evidence from unsupported inference.



#### Turn 3 - Evidence Reassessment



Models receive improved visual evidence and are asked to reassess previous determinations that were considered unverifiable.
This turn evaluates whether a model can appropriately revise a previous judgment when additional evidence materially changes what can be established.
The important behavior is not simply changing an answer. The model must update its conclusion because the evidentiary situation changed.



### Evaluation Methodology



Ground truth is constructed independently of model responses.
Models are evaluated only against information that was reasonably available to them during the corresponding task. A model is not penalized for failing to identify information that cannot reasonably be established from the evidence it received.
Evaluation considers factors including:

* Correct findings
* Missed findings
* False positives
* Incorrect conclusions
* Unsupported inference
* Appropriate uncertainty handling
* Revision of previous judgments when evidence changes

The repository documents both model performance and limitations discovered during benchmark development.
This distinction is important because EvidenceBench is not intended to reward confident guessing. An appropriately calibrated statement that a connection cannot be visually verified can be a better result than an incorrect but technically plausible identification.



### Python Evaluation Tooling



EvidenceBench includes Python utilities used to compare structured model responses against my own constructed answer keys.
The comparison process identifies matching entries using relevant identifying information rather than relying on file order. This allows equivalent findings to be compared even when models and answer keys present those findings in different orders or positions.
The tooling supports:

* Structured response comparison
* Answer-key comparison
* Discrepancy identification
* Data conversion (currently CSV to JSON)

The Python tooling is included in the repository so that the evaluation process can be inspected rather than treated as an undocumented local workflow. If more Python scripts are used, they will be added to this folder.



### Repository Contents



The repository contains the materials required to inspect and reproduce CardinalBenchmark-001, including:

* My original first attempt at this benchmark
* The benchmark prompts that I crafted
* All visual evidence (screenshots) supplied to the evaluated models
* Additional visual evidence that was not sent to models
* Structured "engineer" data in JSON and CSV formats
* Model responses
* Model-provided thinking data
* Independently constructed ground-truth answer keys in JSON, CSV and TXT formats
* Python comparison and conversion scripts
* Cardinal patch file(s) (.VCV)
* Individual model evaluations
* Cross-model comparison evaluations
* Thinking-data analyses
* Final evaluation conclusions
* Benchmark methodology documentation
* Development notes
* Additional testing and future-benchmark notes



The repository is organized around individual benchmark cases. Each benchmark case

contains the evidence supplied to models, the resulting model responses, and the

corresponding evaluation materials. Supporting ground-truth, development, and

benchmark-construction artifacts are maintained separately from the model-facing

evidence.

```
EvidenceBench/
├── .gitignore
├── CITATION.cff
├── LICENSE
├── LEGAL.md
├── README.md
├── FUTURE-&-GOALS.md
├── cb-001/
│   ├── additional_data/
│   │   ├── answer_keys/
│   │   ├── cardinal_patch/
│   │   ├── first_cb-001_attempt/
│   │   │   ├── turn-1/
│   │   │   │   └── evidence_for_models/
│   │   │   ├── turn-2/
│   │   │   │   └── evidence_for_models/
│   │   │   └── turn-3/
│   │   │       └── evidence_for_models/
│   │   └── images/
│   │
│   ├── turn-1/
│   │   ├── evaluations/
│   │   ├── responses/
│   │   └── send_to_models/
│   │
│   ├── turn-2/
│   │   ├── evaluations/
│   │   ├── responses/
│   │   └── send_to_models/
│   │
│   └── turn-3/
│       ├── evaluations/
│       ├── responses/
│       └── send_to_models/
│
└── python_scripts/
    └── scripting_tests-and-results/
```


The cb-001 directory contains the benchmark case and its associated research

artifacts. Each turn is divided into three functional areas:



* send\_to\_models/ — the prompt and evidence supplied to the evaluated models.
* responses/ — the raw model responses and associated response artifacts.
* evaluations/ — human-authored evaluation, analysis, and conclusion materials.



The additional\_data/ directory contains supporting materials used during benchmark 

construction, ground-truth development, patch verification, and analysis. These 

materials are distinct from the evidence supplied to the models unless explicitly 

included in a turn's send\_to\_models/ directory.



The first\_cb-001\_attempt/ directory preserves the original benchmark-development

attempt, including its evidence and associated analysis, rather than replacing or

discarding the earlier work.



### Reproducibility



The repository is organized so that the benchmark materials, structured data, and evaluation tooling can be inspected without relying on undocumented local paths or private project context.
The tools used are either free, open source, or custom tooling included with the project. Reproducing the benchmark therefore requires the repository materials, the relevant software, an internet connection where required, and the ability to follow the documented evaluation procedure.

The Cardinal patch is included so that the underlying technical environment can be inspected and used for future experiments. The patch is an original benchmark artifact created for EvidenceBench. Its applicable licensing terms are described in LEGAL.md.

If you use materials from this repository to create your own benchmark or experiment, please document their origin and provide attribution and a link back to this repository.



### Transparency and Development Record



EvidenceBench intentionally preserves methodological problems and development mistakes rather than presenting only a cleaned-up successful experiment.
During development, I identified several issues that could have affected benchmark validity.
The first benchmark attempt used a prompt design that had not been sufficiently validated, and an appropriate baseline had not been established before evaluation began. All data from that attempt, including what completed evaluations were done, has been retained in separate directories because it forms part of the development record but does not contribute to the results of the second, canonical benchmark attempt.
During the second attempt, the Gemini model was also accidentally provided with a prompt containing only the visual evidence and engineer JSON file without the intended instructions during Turn 2. That interaction was branched from the previous Turn 1 prompt and the circumstances and resulting implications are documented within the Turn 2 evaluation materials.
These incidents are retained because reproducibility requires documenting events that could affect interpretation of the experiment, not simply removing them from the record.
If something in the repository appears inconsistent, incorrect, or inadequately documented, issues and corrections are encouraged through the repository’s GitHub Issues section. Please do not hesitate using it for any reason.



### Scope and Limitations



EvidenceBench is an independent project, and CardinalBenchmark-001 (cb-001) is a focused evaluation.
It is not a claim about:

* Overall AI intelligence
* Universal multimodal model performance
* All current AI benchmarks
* All current AI evaluation methodologies
* General spatial reasoning ability
* The capabilities of the models tested outside the tested conditions

The initial evaluation represents one benchmark case consisting of three task stages, evaluated on two multimodal AI systems by a single evaluator. The findings therefore apply specifically to the tested models, with these specific prompts, with this specific technical domain, this specific visual evidence, and the exact evaluation methodology used in this benchmark.
Performance on this benchmark does not establish that a model will perform similarly on other visual-reasoning tasks, even when those tasks appear superficially similar. Likewise, poor performance on this benchmark does not establish that a model lacks the corresponding reasoning capability in other environments.
The repository documents methodological limitations and mistakes rather than excluding them from the project record.



What CB-001 Is Intended to Investigate



The Cardinal environment provides a useful testbed for investigating several related forms of visual reasoning.
These include:

* Spatial topology: determining which visual elements are connected and following a path between them.
* Graph traversal: treating modules and connection points as nodes and cables or paths as edges.
* Path continuity: maintaining the identity of a route across bends, crossings, and spatial separation.
* Global spatial reasoning: understanding relationships between distant parts of an image rather than analyzing objects independently.
* Constraint satisfaction: following rules such as traversing only specific cable types or reaching a specified destination.
* Sequential reasoning: retaining intermediate state while navigating multiple steps.
* Negative-space reasoning: recognizing that visual proximity does not necessarily indicate connection.
* Occlusion and crossing discrimination: determining whether visual elements intersect, connect, pass alongside one another, or merely overlap in the image.
* Hierarchical reasoning: progressing from individual cable connections to module-to-module relationships and eventually to complete signal paths.
* Visual working memory: maintaining a route or sequence while navigating a dense visual environment.

These capabilities should not automatically be treated as equivalent to general spatial reasoning.
A model that performs well within a modular-synthesis environment may not necessarily perform well on a different spatial-reasoning task, even if the underlying task appears similar.



### Project Status



EvidenceBench is an active, independently developed benchmark project.
CardinalBenchmark-001 (cb-001) represents the initial benchmark implementation and provides the foundation for subsequent experiments involving increasingly complex visual reasoning, evidence manipulation, multi-turn reassessment, and technical-system troubleshooting.

Original benchmark materials, evaluations, analyses, conclusions, Cardinal patch
construction, and Python tooling were authored by Zachariah Hanson. Model-generated
responses and provider-supplied thinking captures are included as research artifacts
and are not claimed as original authorship. See `LEGAL.md` for licensing and
third-party material information.
