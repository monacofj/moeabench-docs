---
title: "MoeaBench: An Extensible Analytical Framework for Multi-objective Evolutionary Optimization"
tags:
  - Python
  - multi-objective optimization
  - evolutionary algorithms
  - benchmarking
  - reproducible research
authors:
  - name: Francisco José Monaco
    affiliation: 1
    corresponding: true
  - name: A. C. B. Delbem
    affiliation: 1
  - name: Abraham Kuruvilla
    affiliation: 2
  - name: Fernando Ferreira da Silva
    affiliation: 1
affiliations:
  - name: Institute of Mathematical and Computer Sciences, University of São Paulo, Brazil
    index: 1
  - name: Ribeirão Preto Medical School, University of São Paulo, Brazil
    index: 2
date: 11 November 2026
bibliography: paper.bib
---

# Summary

Multi-objective optimization investigates problems in which improving one criterion may worsen another. Evolutionary algorithms can generate sets of candidate solutions that represent different compromises, but comparing algorithms requires more than inspecting a final set or a single performance score. Researchers must organize repeated stochastic runs, interpret measurements across problem settings, inspect how populations evolve, and preserve the experimental context needed to reproduce their conclusions.

MoeaBench is an open-source Python framework designed for these analytical tasks. It combines configurable optimization experiments with performance metrics, statistical comparisons, diagnostic reports, and spatial and temporal visualizations. Its analytical interfaces accept structured experimental objects and connect numerical results to their underlying populations, runs, and metadata. The goal is to help researchers move from raw optimization output to documented, inspectable evidence without having to reconstruct the same analysis pipeline for every experiment.

# Statement of need

Evolutionary multi-objective optimization has a substantial ecosystem of algorithms, test problems, and performance indicators. Nevertheless, experimental findings can be difficult to compare when each research group independently implements data extraction, aggregation, reference construction, normalization, visualization, and statistical evaluation. These choices are scientifically consequential: even an established indicator may be misleading if its reference points, scales, or evaluation conditions are not explicit.

MoeaBench addresses the need for a coherent analysis-oriented workflow. Its intended users include researchers who develop optimization algorithms, evaluate their behavior on benchmark problems, or apply multi-objective optimization to scientific and engineering tasks. The framework treats replicated executions and the evolution of solution populations as first-class data, so that convergence, structural properties, and variation between runs can be examined in context. It also provides reusable interfaces for integrating custom problems and algorithms.

Rather than introducing a new optimizer as its main contribution, MoeaBench emphasizes the reproducible analysis and interpretation of optimization experiments.

# State of the field

Established platforms such as pymoo [@blank2020pymoo], jMetalPy [@benitez2019jmetalpy], and PlatEMO [@tian2017platemo] provide extensive support for multi-objective optimization. These projects already include benchmarking facilities, quality indicators, and, to different degrees, visualization and statistical analysis. MoeaBench therefore should not be understood as filling an absolute absence of analytical tools.

Its distinguishing emphasis is the organization of analysis itself. The framework places an experiment and its repeated runs at the center of a consistent data model, provides domain-specific analytical operations that produce structured results, and connects those results to reporting and visualization interfaces. Calibration, provenance, and the semantic interpretation of indicators are explicit architectural concerns.

This design was pursued as a separate framework because it combines solver-agnostic experimental organization with a particular analysis-first object model and reporting contract. It can make use of existing optimization packages, including pymoo, while defining its own analytical workflows. The final version of this section should compare representative workflows and capabilities against these alternatives using directly reproducible examples rather than categorical claims of superiority.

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
