---
title: "MoeaBench: An Extensible Analytical Framework for Multi-objective Evolutionary Optimization"
tags:
  - Python
  - multi-objective optimization
  - evolutionary algorithms
  - benchmarking
  - reproducible research
authors:
  - name: Fernando Ferreira da Silva
    affiliation: 1
  - name: Alexandre Cláudio Botazzo Delbem
    affiliation: 1
  - name: Abraham Kuruvilla
    affiliation: 2
  - name: Francisco José Monaco
    affiliation: 1
    corresponding: true
affiliations:
  - name: Institute of Mathematical and Computer Sciences, University of São Paulo, Brazil
    index: 1
  - name: Ribeirão Preto Medical School, University of São Paulo, Brazil
    index: 2
date: 11 November 2026
bibliography: paper.bib
---

# Summary

Comparative studies of multi-objective evolutionary algorithms (MOEAs) depend on stochastic experiments whose results are sensitive to randomization, normalization, reference points, and the computing environment. MoeaBench is an extensible Python framework that provides a higher-level abstraction for designing, executing, and analyzing these experiments. It orchestrates established optimization and scientific computing libraries through a unified interface, allowing researchers to focus on experimental design and interpretation while reducing repetitive, error-prone programming and implicit implementation choices that can compromise reproducibility and comparability.

The framework systematically manages random seeds, normalization scales, reference points, and calibrated baselines to establish consistent evaluation conditions and support reproducibility and comparability across studies. It records experimental configurations and results, while environment verification and numerical stability checks help identify discrepancies arising from differences in runtime environments, library versions, and numerical implementations.

Its data model organizes experiments into independent runs and successive populations, connecting performance metrics, statistical comparisons, visualizations, and explanatory reports to their experimental context. MoeaBench provides implementations of classical benchmark problems and interfaces to established evolutionary algorithms. Through explicit plugin contracts, researchers can incorporate their own problems and algorithms without modifying the framework's source code. Together, these capabilities support systematic, transparent, and interpretable experimental research in multi-objective optimization.

# Statement of need

Research on multi-objective evolutionary algorithms (MOEAs) relies on controlled comparisons across benchmark problems, algorithm configurations, and repeated independent runs. The validity of these comparisons depends on methodological choices extending beyond the algorithms themselves, including random seed management, reference fronts, normalization scales, performance indicators, statistical procedures, and computing environments. These choices can substantially affect experimental conclusions. For example, hypervolume values computed using different reference points may lead to inconsistent comparisons, while changes in numerical libraries can alter optimization trajectories even under identical algorithm configurations.

Conducting such experiments typically requires coordinating optimization engines, benchmark implementations, data collection, metric computation, statistical analysis, and visualization. When implemented through separate, experiment-specific scripts, these procedures introduce opportunities for programming errors, inconsistent conventions, and undocumented assumptions. Their consequences include difficulties in reproducing published results, identifying the sources of numerical discrepancies, and comparing findings across independent studies. These challenges become particularly relevant in many-objective optimization, where high-dimensional objective spaces increase computational costs and complicate performance assessment.

Addressing these requirements calls for a unified experimental abstraction that systematically manages execution conditions, preserves provenance, and establishes common evaluation procedures. Such an abstraction must also accommodate new optimization problems and algorithms through well-defined extension interfaces, allowing researchers to investigate original methods under consistent experimental protocols. By making methodological choices explicit and connecting experimental data to statistical analysis and interpretation, this approach supports reproducible, comparable, and auditable research.

# State of the field

Established platforms such as pymoo [@blank2020pymoo], jMetalPy [@benitez2019jmetalpy], and PlatEMO [@tian2017platemo] provide extensive resources for evolutionary multi-objective optimization, including algorithms, benchmark problems, performance indicators, and facilities for experimentation, statistical analysis, and visualization. Together, these platforms constitute a mature ecosystem of optimization and scientific computing tools.

MoeaBench builds upon this ecosystem by introducing an experiment-centric analytical abstraction that orchestrates existing tools under consistent scientific protocols. Its architecture systematically manages methodological choices that affect experimental results, including randomization, normalization, reference points, calibrated baselines, and computing environments. It connects execution histories and experimental metadata to statistical analysis, visualization, and explanatory reports, reducing procedural complexity while making experimental conditions explicit and traceable.

The framework further extends the available benchmarking capabilities with analytical methods for statistical performance comparisons, population stratification, empirical attainment analysis, and structural diagnostics of Pareto approximations. It also provides vectorized implementations of classical benchmark problems, analytical and numerical reference-front construction, and calibration procedures. These capabilities share a common experimental data model, allowing analytical results to be systematically combined, visualized, and interpreted through explanatory reports. Researchers can extend this environment with their own optimization problems and algorithms through explicit plugin contracts, preserving the same experimental and analytical procedures without modifying the framework's source code.

# Software design

MoeaBench is implemented in Python as a modular framework organized around an object-oriented experimental model. An `Experiment` encapsulates the optimization problem (MOP), evolutionary algorithm (MOEA), execution configuration, and collected results. Each experiment contains independent `Run` objects, which retain successive `Population` states throughout the evolutionary process. Each population preserves the correspondence between decision variables and objective values, enabling analysis in both the decision and objective spaces. Numerical data are represented through NumPy-compatible structures, including `SmartArray`, which preserves contextual information such as labels and data origin. This hierarchy supports input-polymorphic analytical methods: the same interface can operate on an entire experiment, an individual run, or a population snapshot, automatically selecting the relevant data while preserving its experimental context.

The execution architecture uses wrappers to coordinate established optimization engines, including pymoo and DEAP, through common interfaces. Extensibility is provided by explicit contracts for user-defined MOPs and MOEAs: researchers implement the required problem-evaluation or algorithm-execution methods, and their components become available to the framework's experimental and analytical infrastructure. MoeaBench also supplies vectorized implementations of classical DTLZ and DPF benchmark problems and interfaces to established evolutionary algorithms. Reference Pareto fronts are obtained through analytical sampling when available or numerical approximation when necessary, with calibration procedures supporting the construction and validation of reference data.

The analytical architecture separates metric computation (`metrics`), statistical and structural analysis (`stats`), diagnostic synthesis (`clinic`), and visualization (`view`). Alongside performance indicators, the framework supports population stratification and statistical comparisons of distributions in both objective and decision spaces. These analyses help researchers examine how algorithms distribute their solutions and whether similar objective-space performance corresponds to different regions of the decision space. Analytical methods produce structured results containing numerical values, supporting data, and contextual metadata. Reporting methods provide explanatory summaries, while visualization methods present complementary spatial, temporal, and statistical perspectives. Computational efficiency is addressed through NumPy vectorization, memory-aware processing, and specialized numerical backends. For computationally demanding indicators in many-objective optimization (MaOPs), such as hypervolume, the framework selects between exact algorithms and reproducible Monte Carlo approximations according to dimensionality and computational cost.

Reproducibility is supported throughout the experimental lifecycle. Deterministic seed management controls stochastic executions and derives independent random streams for internal algorithm components. Selective persistence preserves configurations, results, population histories, and scientific metadata in portable archives. Environment provenance records relevant software versions, while separate compatibility and numerical stability checks compare runtime conditions and representative numerical behavior against certified references. Finally, calibration procedures and automated unit, integration, and stability tests provide mechanisms for detecting numerical inconsistencies and regressions across software revisions.

# Research impact statement

Development of MoeaBench began in 2024 as part of research on the experimental evaluation of multi-objective evolutionary algorithms. The framework became the central software artifact of Fernando Ferreira da Silva's 2026 master's dissertation at the University of São Paulo [@silva2026moeabench]. The dissertation documents its architecture and demonstrates its application to experimental studies involving benchmark problems, repeated stochastic runs, performance indicators, statistical comparisons, population structure analysis, and integrated reporting.

MoeaBench is also being used by researchers from other local research groups to organize and analyze multi-objective optimization experiments. Its extensible architecture allows researchers to introduce new problems and algorithms while retaining common experimental procedures and analytical methods. The ability to preserve configurations, execution histories, numerical references, and scientific metadata supports collaborative research, independent reanalysis, and the comparison of experimental results.

The public repository provides executable examples, benchmark implementations, automated tests, and architectural documentation that support adoption and further development. Community participation is reflected in external contributions, including a merged pull request addressing mutation-rate behavior, as well as proposals to improve example validation and extend the available benchmark suites. Together, these activities demonstrate the framework's research use and its development as a reusable infrastructure for experimental studies in multi-objective optimization.

# AI usage disclosure

OpenAI ChatGPT (GPT-6) was used to assist in preparing this initial manuscript and the associated JOSS submission checklist. The MoeaBench repository also discloses earlier AI assistance with maintenance, defect detection, code auditing, test automation, and documentation. Before submission, the authors will verify and complete the inventory of tools and model versions, specify the nature of assistance for each activity, and document their human review and validation of AI-assisted outputs. Scientific conception, architectural decisions, authorship, and responsibility for accuracy remain with the human contributors.

# Acknowledgements

Funding sources, contributor acknowledgements, and any relevant conflict-of-interest declarations will be verified and completed before submission.

# References
