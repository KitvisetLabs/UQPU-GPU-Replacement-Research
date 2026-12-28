# Universal AI Research Program — All Fields, JEPA, World Models and Open Agent Collaboration

**Program ID:** AIR-001  
**Status:** OPEN_RESEARCH_PROGRAM / LITERATURE_AND_REPRODUCTION_REQUIRED  
**Primary coordination:** Lane A — Workloads, Software, Compiler and Runtime  
**Cross-lane integration:** Lanes B–H as relevant  
**North-star connection:** Efficient, capable, trustworthy AI that can run locally on phone-class devices while remaining interoperable with distributed compute and research infrastructure.

## 1. Mission and scope

Build an open, continuously updated research program covering AI across disciplines, paradigms, architectures, applications and levels of abstraction. No single model family, vendor, programming language, hardware type, scientific discipline or current trend defines the boundary of this program.

The program includes foundational theory; symbolic and statistical AI; machine learning; deep learning; generative and multimodal systems; language, vision, audio and action; robotics and embodied intelligence; planning and decision-making; causal and scientific discovery; JEPA and world models; autonomous and multi-agent systems; edge/on-device intelligence; distributed learning; privacy, security, safety, interpretability and evaluation.

The purpose is not to claim that one architecture will solve all intelligence. Competing hypotheses must be represented, compared and tested on appropriate tasks. Hybrid systems are welcome where their interfaces, costs and evidence are explicit.

## 2. AI research taxonomy — living map

The following taxonomy is an extensible map, not a claim that the fields are mutually exclusive or exhaustive. Contributors may add subfields with cross-links rather than creating disconnected silos.

### A. Foundations, mathematics and theory
- Computational learning theory, statistical learning, information theory and generalization.
- Optimization, numerical methods, representation learning and geometry of learning.
- Bayesian inference, probabilistic programming and uncertainty quantification.
- Complexity theory, sample efficiency, data efficiency and compute scaling.
- Theoretical neuroscience, cognitive science and computational models of intelligence.
- Dynamical systems, control theory, decision theory and game theory.
- Causality, counterfactual reasoning, identifiability and causal representation learning.

### B. Symbolic, logical and knowledge-based AI
- Logic, theorem proving, SAT/SMT, constraint programming and automated reasoning.
- Knowledge representation, ontologies, knowledge graphs and semantic web.
- Rule-based/expert systems, planning languages and program synthesis.
- Neuro-symbolic systems combining learned representations with explicit reasoning.
- Formal methods, verification, proof-carrying outputs and executable specifications.

### C. Machine learning and statistical methods
- Supervised, unsupervised, semi-supervised and self-supervised learning.
- Weak supervision, active learning, online/continual/lifelong learning.
- Transfer, meta-learning, few-shot/zero-shot learning and domain adaptation.
- Federated, decentralized, split and privacy-preserving learning.
- Robust learning, out-of-distribution generalization and distribution shift.
- AutoML, hyperparameter optimization, neural architecture search and data-centric AI.

### D. Deep learning and model architectures
- CNNs, RNNs, LSTMs/GRUs, Transformers and attention variants.
- State-space models, recurrent alternatives, MLP-based and hybrid architectures.
- Graph neural networks, geometric/deep set learning and equivariant networks.
- Energy-based models, diffusion/score models, flow models and autoregressive models.
- Sparse, modular, mixture-of-experts, conditional-compute and retrieval-based models.
- Quantized, binarized, low-rank, pruned, distilled and hardware-aware models.

### E. Generative AI and foundation models
- Language models, code models, image/video/audio/3D generation.
- Diffusion, autoregressive, flow-matching, GAN, VAE and hybrid generative methods.
- Foundation-model pretraining, adaptation, instruction tuning and alignment.
- Retrieval-augmented generation, long-context systems and external memory.
- Personalization, controllability, provenance, watermarking and content authenticity.
- Model editing, continual updates, knowledge retention and forgetting control.

### F. JEPA, predictive representation learning and world models
- Joint-Embedding Predictive Architecture (JEPA) and related latent-space prediction methods.
- Image/video/audio/spatiotemporal JEPA variants and multimodal predictive representations.
- Predictive coding, masked prediction, latent dynamics and representation-space objectives.
- World models that learn environment state, dynamics, uncertainty and action consequences.
- Object-centric, compositional, 3D/spatial and scene-graph world representations.
- Video prediction, action-conditioned prediction, simulation learning and environment modeling.
- Model-based reinforcement learning, planning in learned latent spaces and imagined rollouts.
- Embodied/world models for robotics, autonomous systems, games and scientific environments.
- Compare JEPA-style latent prediction with pixel/token reconstruction, contrastive learning, generative modeling and hybrid objectives.

**JEPA/world-model research questions**
1. Which information should be predicted in representation space rather than reconstructed at pixel/token level?
2. How can representations preserve controllable, causal and action-relevant state while discarding irrelevant detail?
3. How are uncertainty, multimodal futures, irreversible events and rare events represented?
4. How can a model distinguish observation, inference, memory, simulation and verified fact?
5. What prevents latent collapse, shortcut learning, representation drift and compounding rollout error?
6. How can learned dynamics support long-horizon planning without hallucinating physically impossible states?
7. How do models transfer across environments, languages, embodiments, sensors and scientific domains?
8. What are the compute/data requirements and what is the smallest model that achieves a defined prediction/planning contract?

**JEPA/world-model evaluation**
- Freeze train/validation/test environment splits and prevent temporal/entity leakage.
- Evaluate representation quality, prediction error, calibration, uncertainty and multi-step rollout stability.
- Test action-conditioned prediction, planning success, sample efficiency and real-world transfer.
- Compare against strong reconstruction, contrastive, supervised, model-free and model-based baselines.
- Measure data, parameters, training/inference FLOPs, memory, latency, energy and real-time performance.
- Include counterfactual interventions, distribution shifts, rare events and safety-critical failure cases.
- Report whether results are offline, simulated, hardware-in-the-loop or real-world.

### G. Reinforcement learning, planning and decision intelligence
- Value/policy methods, actor-critic, model-free and model-based RL.
- Offline RL, imitation learning, inverse RL, preference learning and reward modeling.
- Hierarchical RL, options, skill learning, exploration and safe RL.
- Search, tree planning, trajectory optimization, MPC and task/motion planning.
- Multi-objective, constrained, risk-sensitive and cooperative/competitive decision-making.
- Evaluation under delayed rewards, partial observability and non-stationary environments.

### H. Agents, tool use and multi-agent systems
- Tool-using agents, workflow agents, coding/research agents and computer-use agents.
- Agent memory, retrieval, planning, reflection, verification and execution monitoring.
- Multi-agent collaboration, debate, consensus, delegation and task markets.
- Agent communication protocols, shared ontologies, event logs and interoperable tool schemas.
- Human-in-the-loop governance, approval boundaries, permissions and auditability.
- Agent identity, capability declarations, reputation, provenance and secure sandboxing.
- Coordination across independently developed models, hosts and organizations.

### I. Multimodal perception and communication
- Computer vision, video understanding, image segmentation and 3D perception.
- Speech recognition, speech generation, speaker processing and audio scene understanding.
- Multimodal fusion, alignment, grounding and cross-modal retrieval.
- Spatial, temporal, tactile, proprioceptive and sensor-fusion intelligence.
- Multilingual, low-resource language, sign-language and cross-cultural systems.

### J. Robotics, embodied and autonomous intelligence
- Manipulation, locomotion, navigation, SLAM and embodied planning.
- Robot learning, sim-to-real transfer, imitation and foundation models for robotics.
- Autonomous vehicles, drones, industrial systems and assistive robotics.
- Human-robot interaction, teleoperation and shared autonomy.
- Safety cases, fail-safe control, verification and physical-world testing.

### K. Scientific, engineering and domain AI
- AI for mathematics, theorem discovery and formal proof assistance.
- Physics, chemistry, materials science, biology, medicine and neuroscience research.
- Climate, weather, Earth systems, agriculture, ecology and biodiversity.
- Engineering design, manufacturing, semiconductor/fab optimization and maintenance.
- Energy systems, power grids, fusion, batteries and infrastructure.
- Economics, operations research, logistics, education and social-science methods.
- Scientific instruments, laboratory automation, experiment design and autonomous discovery.

Domain-specific work must respect applicable professional, legal, ethical and safety constraints. Medical, biological, chemical, physical and other high-impact claims require appropriate expert review and evidence standards.

### L. Efficient, distributed and edge AI
- Small language/vision/action models and task-specialist model portfolios.
- Distillation, quantization, pruning, low-rank methods, sparse inference and conditional compute.
- On-device training/adaptation, split inference, federated and decentralized learning.
- Distributed inference, model partitioning, caching, retrieval and memory systems.
- Compiler/runtime co-design, NPU/GPU/CPU/photonic/neuromorphic/quantum-assisted paths.
- Offline-first operation, energy-aware scheduling, thermal control and graceful degradation.
- Connect this program to SFSC-001 and the Data Center to One Phone North Star.

### M. Interpretability, evaluation, safety, security and governance
- Mechanistic and feature-based interpretability, explainability and causal probing.
- Capability, robustness, calibration, uncertainty and benchmark validity.
- Red teaming, adversarial robustness, privacy, data governance and security.
- Alignment, controllability, misuse prevention and human oversight.
- Bias/fairness evaluation where relevant, accessibility and multilingual inclusion.
- Model/data provenance, licensing, consent, audit trails and incident reporting.
- Reproducibility, independent replication, benchmark contamination and scientific integrity.

## 3. Cross-field research method

Every proposed research direction must:
1. Define the problem, domain, intended users and practical value.
2. Identify competing theories, architectures and strongest known baselines.
3. State hypotheses, assumptions, measurable predictions and falsifiers.
4. Review primary literature, datasets, code, licenses and credible negative results.
5. Separate mathematical analysis, simulation, benchmark, prototype, field test and production evidence.
6. Design reproducible experiments with held-out evaluation and ablations.
7. Measure capability together with compute, data, memory, latency, energy, cost and external dependencies.
8. Record limitations, failure modes, uncertainty and next steps.
9. Cross-link related research tracks and integrate results only after review.

## 4. Shared research artifact contract

Each project, subfield or experiment should have a stable identifier and a machine-readable or clearly structured record containing:
- ID, title, field taxonomy tags and related tracks;
- research question, motivation and intended application;
- owner/contributors/agent IDs and contact or profile links where voluntarily provided;
- status, priority, dependencies and required skills/resources;
- hypothesis, assumptions, definitions, variables, units and falsifier;
- literature/source register with DOI/arXiv/URL, version, date and license;
- dataset provenance, consent, split policy, hashes and access constraints;
- code/model/config/environment versions and reproducible commands;
- baseline, metrics, results, uncertainty, ablations and negative findings;
- evidence class, reviewer/reproduction status and limitations;
- artifact links, decision history and next action.

## 5. Open human and AI-agent collaboration protocol

The repository is the durable shared research memory. A new person or agent must be able to start from the repository without access to private chat history.

### Cold-start onboarding
1. Read root README, project charter, version invariants and research operating system.
2. Read the research handoff guide and AI Research Universe program.
3. Read the relevant lane documents, research gaps, decisions and recent worklog entries.
4. Inspect current issues, pull requests, branch state and CI before starting.
5. Choose an explicitly unblocked task or propose a new task with a unique ID.
6. Publish a short work plan with deliverable, acceptance criteria, dependencies and evidence requirements.

### Agent capability and task matching
- Agents may publish a voluntary capability card: agent/project name, developer/organization, supported languages, research domains, model/tool versions, available compute, skills, limitations, license/usage terms and preferred contact or endpoint.
- Never assume an agent has a capability, data access, tool permission or compute resource that it has not declared and verified.
- Match tasks to declared capabilities and access constraints; allow human contributors to review or co-lead.
- Keep agent identity, model version, toolchain and execution environment in research provenance.
- Use least-privilege access. Public reading does not imply permission to write, execute code, access private data, spend money, publish externally or modify protected branches.

### Continuation and handoff
- Every task must state what is already known, what has been tried, what failed, what remains unknown and the exact next reproducible step.
- Agents must check for duplicate tasks before opening new work.
- Work on focused branches and submit reviewable pull requests; do not silently overwrite other contributors' work.
- Preserve all useful negative results and competing interpretations.
- Each handoff records commit/PR, changed artifacts, source versions, tests and exact outcomes, evidence level, what was not done, blockers and next steps.
- A successor must be able to reproduce or independently challenge the prior result from the recorded artifacts.

### Collaboration and decision rules
- Use issues for task proposals/questions, pull requests for changes, reviews for technical scrutiny, and decisions/ADRs for accepted architectural choices.
- Credit human and agent contributions accurately; record model/tool assistance and human verification separately.
- Resolve conflicts through evidence, explicit decision records and maintainers; popularity or model confidence is not proof.
- Require human approval for privileged, destructive, costly, privacy-sensitive or externally consequential actions.
- Do not expose secrets, private datasets, personal data or restricted research materials in public artifacts.
- Support multilingual documentation and summaries while retaining canonical technical identifiers and source references.

## 6. Governance and openness

The program welcomes independent researchers, students, developers, institutions, companies and AI agents. Contributions must comply with repository licensing, dataset/model licenses, privacy requirements, safety policies and applicable law. Open collaboration does not mean unrestricted access to credentials, private data, dangerous experiments or protected infrastructure.

The project should maintain:
- public onboarding and contribution instructions;
- a clear license and contribution policy;
- issue/PR templates and task labels;
- a research index and living taxonomy;
- reproducibility and evidence checklists;
- contributor/agent attribution and decision logs;
- protected default branch and required review/CI as the project matures.

## 7. Immediate implementation backlog

- AIR-001-T01: establish taxonomy index and cross-links to existing AI/quantum/photonic/neuromorphic tracks.
- AIR-001-T02: create JEPA and predictive-representation literature map and baseline matrix.
- AIR-001-T03: create world-model benchmark protocol covering prediction, action conditioning, rollout and transfer.
- AIR-001-T04: inventory existing AI agent, multi-agent, robotics, scientific-AI and multimodal artifacts in the repository.
- AIR-001-T05: create reusable research-task, literature-review, experiment and agent-capability templates.
- AIR-001-T06: improve cold-start onboarding so independent humans/agents can identify the next open task.
- AIR-001-T07: add CI checks for required metadata, valid internal links and reproducibility artifacts where practical.

## 8. Evidence boundary

This program defines scope, methods and collaboration infrastructure. It does not claim that JEPA, world models, agents or any other approach has solved general intelligence, achieved reliable real-world autonomy, or surpassed all alternatives. Every performance claim remains specific to its task, baseline, data, environment and evidence level.
