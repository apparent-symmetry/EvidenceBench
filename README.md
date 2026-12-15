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

This repository represents my first independently developed multimodal AI benchmark as well as all research products developed for this project and produced through the EvidenceBench project. It is currently on-going.


### The Evaluation Problem


A technically knowledgeable model can often infer how a system *should* work. That does not mean the model can determine how the system *actually works based on the available evidence*. This distinction is central to EvidenceBench. When presented with a modular synthesis patch, a model may correctly understand the function of a module while incorrectly assuming that a particular cable is connected to a particular jack. Likewise, a model may follow a connection's cable for most of its path but lose track of it when it crosses other cables, enters a visually dense region, or shares a similar color to other cables. Because of this, EvidenceBench evaluates whether models can distinguish between:

* Directly observable information
* Visually verifiable information
* Ambiguous or unverifiable information
* Technically inferred information
* Incorrect conclusions

A model should not be considered successful merely because its answer is technically plausible or happens to be correct. The available evidence must support the conclusion, and the reasoning used to reach that conclusion must be consistent with that evidence. A correct conclusion reached through unsupported assumptions or information unavailable in the evidence is not considered a successful result.


### Evaluation Methodology


Ground truth is constructed independently of model responses. Models are evaluated only against information that was reasonably available to them during the corresponding task. A model is not penalized for failing to identify information that cannot reasonably be established from the evidence it has received. The evaluations consider factors including:

* Correct findings
* Missed findings
* False positives
* Incorrect conclusions
* Unsupported inference
* Accurate extraction of information from visual evidence
* Appropriate uncertainty handling
* Revision of previous judgments when evidence changes
* Adhearance to user instructions

The repository documents both model performance and limitations discovered during benchmark development. This distinction is important because EvidenceBench is not intended to reward confident guessing. An appropriately calibrated statement that a connection cannot be visually verified can be a better result than an incorrect but technically plausible identification.


### Repository Contents


The repository contains the materials required to inspect and reproduce each benchmark, including:

* My original first attempt at the benchmark
* All benchmark prompts
* All visual evidence (screenshots) supplied to the evaluated models
* Additional visual evidence that was created for the benchmarks but not sent to models
* All model responses
* All of the available, model-provided thinking data
* Independently constructed ground-truth answer keys in either JSON, CSV or TXT format
* Independently constructed files used as evidence or products for the models being tested to analyze/audit
* Python comparison and conversion scripts as well as any other Python scripts that are created and used for this benchmark
* Cardinal patch file(s) (.VCV)
* Model evaluations
* Cross-model comparison evaluations
* Analysis of thinking-data
* Final evaluation conclusions and notes
* Benchmark documentation
* Development notes
* Additional testing and future-benchmark notes


The repository is organized around individual benchmark cases. Each benchmark case directory contains the evidence supplied to models, the resulting model responses, and the corresponding evaluations and materials. Supporting ground-truth, development, and benchmark-construction artifacts, as well as evaluations and model responses are all maintained separately, though the directory structure has changed over time, rather than retroactively update all previous directorys and risk loosing or mixing up data points, they are left as they were when completed.

```
EvidenceBench/
├── .gitignore
├── CITATION.cff
├── FUTURE-&-GOALS.md
├── LEGAL.md
├── LICENSE
├── README.md
|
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
|   ├── cb-001.00_Gemini x Qwen/
│   |   ├── turn-1/
│   │   |   ├── evaluations/
│   │   |   ├── responses/
│   │   |   └── send_to_models/
│   |   ├── turn-2/
│   │   |   ├── evaluations/
│   │   |   ├── responses/
│   │   |   └── send_to_models/
│   |   └── turn-3/
│   |       ├── evaluations/
│   |       ├── responses/
│   |       └── send_to_models/
|   |
|   ├── cb-001.01_Claude x Meta.ai/
│   |   ├── turn-1/
|   |   |   ├── A_send-to-models/
│   │   |   ├── B_responses/
│   │   |   ├── C_evaluations/
|   |   |   ├── D_thinking-data/
|   |   |   ├── E_thinking-data_analysis/
│   │   |   └── F_conclusions_notes/
│   |   ├── turn-2/
|   |   |   ├── A_send-to-models/
│   │   |   ├── B_responses/
│   │   |   ├── C_evaluations/
|   |   |   ├── D_thinking-data/
|   |   |   ├── E_thinking-data_analysis/
│   │   |   └── F_conclusions_notes/
│   |   └── turn-3/
|   |   |   ├── A_send-to-models/
│   │   |   ├── B_responses/
│   │   |   ├── C_evaluations/
|   |   |   ├── D_thinking-data/
|   |   |   ├── E_thinking-data_analysis/
│   │   |   └── F_conclusions_notes/
│
├── python_scripts/
|   └── scripting_tests-and-results/
|   
└── templates/  
```
The cb-001 directory contains the benchmark case and its associated artifacts. Each turn is divided into three functional areas:

* send\_to\_models/ — the prompt and evidence supplied to the evaluated models.
* responses/ — the raw model responses and associated response artifacts.
* evaluations/ — human-authored evaluation, analysis, and conclusion materials.

The additional\_data/ directory contains supporting materials used during the benchmark construction, ground-truth development, patch verification, and analysis. These materials are distinct from the evidence supplied to the models unless explicitly included in a turn's send\_to\_models/ directory. No duplicate files should exist, if there are two copies of documentation or images, it is because they are in different formats (also potentially different resolutions for images) or were used during two separate prompting turns. 

The first\_cb-001\_attempt/ directory preserves the original benchmark-development attempt, including its evidence and associated analysis, rather than replacing or discarding the earlier work.

Each file is named so the reading order is preserved. Starting with the prompt (found in the 'send_to_models/' directory), then moving onto the responses, labeled with letters A, B, D and E. Evaluations are labeled with letters C, F and G. Starting with the responses (A + B), then moving into the evaluation of those responses (C). Once that is completed, the thinking captures (D + E) are included if one is so inclined to read them as they can be very interesting and provide additional context as to why responses turned out the way they did. The analysis of those thinking captures (F) is kept separate from the evaluations, as I did not think that reading a summarized collection of the thinking data was appropriate to be included in the evaluation. If, in the future, the full capture of thinking data is released with model responses, I will reconsider this. Ending with the final conclusion (G) which takes everything into account and offers thoughts about the turn, what went wrong, what could be changed in the future and what comes next with the current benchmark. 

The relevant data is, therefore, the prompt, followed by files A, B and then C. Everything else is included only for inspection and those who find themselves curious. 


### Python Evaluation Tooling


EvidenceBench also includes all of the Python utilities that were used in order to compare structured model responses against my own constructed answer keys. The comparison process has identified matching entries using relevant identifying information rather than relying on file order. This allows for equivalent findings to be compared even when the model's response and the answer key do not line up exactly. For example, the first connection on a module being listed with "ID01," so that no matter where it is placed in the response or in the documentation, it can still be matched and compared. The tooling created so far supports:

* Structured response comparison
* Answer-key comparison
* Discrepancy identification
* Data conversion (currently CSV to JSON)

I've also included it as another part of the evaluation process that can be inspected, rather than treating it as an undocumented local workflow. If more Python scripts are used, they will be added to this directory.


### Reproducibility


The repository is organized so that the benchmark materials, structured data, and evaluation tooling can be inspected without relying on undocumented local paths or private project context. The tools used are either free, open source, or custom tooling included in this repository. Reproducing the benchmark, therefore, requires the repository materials, the relevant software, an internet connection (where required), and the rest requires following along with the documentation.

The Cardinal patch is included so the underlying technical environment can be inspected and used for future experiments. The patch is an original benchmark artifact created for EvidenceBench. Its applicable licensing terms are described in LEGAL.md.

If you use materials from this repository to create your own benchmark or experiment, document their origin and provide attribution and link back to this repository. More info can be found in LEGAL.md, LICENSE, and CITATION.cff.


### Transparency and Development Record


EvidenceBench intentionally preserves methodological problems and development mistakes rather than presenting a cleaned-up experiment. During the development of cb-001, I identified several issues that could have affected benchmark validity. The first attempt used a prompt design that had not been sufficiently validated, and an appropriate baseline had not been established before moving onto Turn 2. All data from that attempt, including what completed evaluations were done, has been retained in separate directories because it forms part of the development record but does not contribute to the results of canonical benchmark. During the second attempt, the Gemini model was also provided with a prompt containing only the visual evidence and engineer's JSON file without the intended instructions (actual prompt) during Turn 2. That interaction was branched from the previous, Turn 1 prompt, and the circumstances and resulting implications are documented within the Turn 2 evaluation materials. These incidents are retained because I believe that reproducibility requires documenting events that could affect one's interpretation of the experiment, not simply removing them from the record. If something in the repository appears inconsistent, incorrect, or inadequately documented, issues and corrections are encouraged through this repository’s Issues section. Please do not hesitate using it for any reason at all.


### Scope and Limitations


EvidenceBench is an independent project, and CardinalBenchmark-001 (cb-001) is a focused evaluation.
It is not a claim about:

* Overall AI intelligence
* Universal multimodal AI performance
* Current AI benchmarks
* Current AI evaluation methodologies
* AI's general spatial reasoning ability
* The capabilities of the models tested outside of the tested conditions contained herein. 

The initial evaluation represents one benchmark case consisting of three task stages, evaluated on two multimodal AI systems by a single evaluator. The findings therefore apply specifically to the tested models, with these specific prompts, with these specific screenshots and documentation, with this specific technical domain, and the exact evaluation methodology used in this benchmark.
Performance on this benchmark does not establish that a model will perform similarly on other visual-reasoning tasks, even when those tasks appear superficially, or unsuperficially similar. Likewise, poor performance on this benchmark does not establish that a model lacks the corresponding reasoning capability in other environments. The repository documents methodological limitations and mistakes rather than excluding them from the project record.


### Project Status


EvidenceBench is an active (as of 10-2026), independently developed benchmark project. CardinalBenchmark-001 (cb-001) represents the initial benchmark implementation and provides the foundation for subsequent experiments involving complex visual reasoning, evidence manipulation, multi-turn reassessment, and technical-system troubleshooting.

Original benchmark materials, evaluations, analyses, conclusions, Cardinal patch construction, and Python tooling were authored by Zachariah Hanson. Model-generated responses and provider-supplied thinking captures are included as research artifacts and are not claimed as original authorship. See `LEGAL.md` for licensing and third-party material information.