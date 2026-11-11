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

MoeaBench separates the execution of optimization experiments from the interpretation of their outcomes. The central data model connects an Experiment to its stochastic Runs and their successive Populations. This hierarchy preserves the context of a measurement: which problem and algorithm produced the data, how runs were grouped, and which population or generation was analyzed.

The framework exposes semantically distinct interfaces for performance metrics, statistical synthesis, diagnostic analysis, visualization, and operational support. Analytical operations may produce structured result objects rather than only scalar values; these objects can retain labels, configuration, and supporting evidence for subsequent inspection. Reporting methods and visualizations operate on this analytical representation. Separating these responsibilities helps avoid embedding numerical interpretation inside presentation code.

The package also supports extension through externally supplied algorithms and optimization problems. Its interface design reduces repetitive extraction of population arrays while preserving explicit distinctions among experiments, individual runs, and snapshots. This is a deliberate trade-off: a richer scientific data model requires more internal structure, but provides a consistent basis for cross-run comparisons and provenance-aware reports.

Numerical integrity and reproducibility influence the architecture. The repository documents reference construction, normalization, calibration procedures, numerical regression baselines, and a test hierarchy encompassing unit, integration, and stability checks. These resources are intended to make both the meaning and implementation of diagnostic results inspectable. Architectural decisions and API contracts are recorded in the software documentation rather than duplicated in this paper.

# Research impact statement

MoeaBench has been developed as part of a research program on evolutionary multi-objective optimization. The public repository provides example analyses, documented benchmark problems, test procedures, calibration scripts, and reference data for examining numerical behavior. Its analytical workflow supports repeated-run evaluation and inspection of convergence and population structure, rather than being limited to a single demonstration.

These materials provide a reproducible foundation for scientific use, but a JOSS submission must also substantiate actual research impact. Before submission, this section must identify the research studies or publicly inspectable experimental artifacts that have used MoeaBench, with citations or stable links, and distinguish internal development validation from independent adoption. No unverified claim of external users, published impact, or comparative performance is made here.

# AI usage disclosure

OpenAI ChatGPT (GPT-6) was used to assist in preparing this initial manuscript and the associated JOSS submission checklist. The MoeaBench repository also discloses earlier AI assistance with maintenance, defect detection, code auditing, test automation, and documentation. Before submission, the authors will verify and complete the inventory of tools and model versions, specify the nature of assistance for each activity, and document their human review and validation of AI-assisted outputs. Scientific conception, architectural decisions, authorship, and responsibility for accuracy remain with the human contributors.

# Acknowledgements

Funding sources, contributor acknowledgements, and any relevant conflict-of-interest declarations will be verified and completed before submission.

# References
