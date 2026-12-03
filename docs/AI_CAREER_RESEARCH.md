# AI job skills research

Web research done on 2026-12-02 into what AI engineering jobs ask for, how this project
compares, and which AWS skills and certifications fit. Project ideas are in
[`AI_PROJECT_IDEAS.md`](AI_PROJECT_IDEAS.md).

Most market sources below are blog or vendor analyses of job postings, so treat
percentages as directional. The AWS facts come from AWS's own pages. Check exam prices,
versions and service names again before acting on them.

A second pass on the same day checked each claim against further sources. Its results
are in [Second check](#second-check-2026-12-02), and the sections below carry the
corrected wording.

## Summary

- LLMs and Python lead every study. Evals and agents come next in the 390-posting
  study. The curriculum is built around these, and the eval harness is already the
  strongest part of the repo.
- LangChain appears in 10% to 25% of postings depending on the study. One framework
  lesson is enough. Understanding the workflow matters more than the framework.
- The gaps worth closing are `asyncio`, LLM tracing, guardrails, fine-tuning,
  quantization and serving, infrastructure as code, and a deployed AWS project.
- Most postings ask for experienced engineers. Four years of software engineering plus
  IT consulting puts you in the experienced group; the portfolio has to prove the
  AI-specific part.

## Coverage of the "Applied AI Engineering" article

Audit of this repository on 2026-12-02 against the article's skill list.

| Status | Items |
|---|---|
| Built | Python and API clients; FastAPI; Git and GitHub; Pydantic structured outputs and prompt versions; eval harness (22 emails, held-out split, repeated runs, invented-value count); Ollama and LM Studio; Hugging Face and PyTorch inference; SQL; LangChain (lesson 12.2, in progress) |
| Scheduled, not started | RAG, embeddings and Qdrant (Milestone 6); agents, tool calling and MCP (Milestone 7); DeepEval (Milestone 8); Docker (Milestone 9); AWS and GitHub Actions (Milestone 10); telemetry (Milestone 11); PDF ingestion (lesson 4.3) |
| Added to the curriculum on 2026-12-02 | `asyncio` (5.2); NumPy (6); Pandas and a 50-case eval set (8); quantization, GGUF, llama.cpp and vLLM (12.3); LoRA and QLoRA (12.4) |
| Not planned | Instructor, pgvector, Pinecone, LangGraph, LlamaIndex. The article lists them as alternatives to tools the plan already uses |

## What employers ask for

One study read 390 AI engineer postings at 69 companies in July 2026:

| Skill | Share of postings |
|---|---|
| LLMs | 63% |
| Python | 59% |
| Evals | 56% |
| Agents | 50% |
| PyTorch | 33% |
| RAG | 26% |
| Fine-tuning | 26% |
| TensorFlow | 18% |
| LangChain, LangGraph and LlamaIndex combined | 10% |

A larger study of 4,155 postings broadly agrees: LLMs 55.5%, agents 47.3%, generative
AI 40.6%, RAG 39.6%.

A third sample, from the same job board as the 4,155-posting study, covered 3,449
postings in May 2026. It is a separate snapshot, so its numbers are not combined with
the others:

| Skill | Share of postings |
|---|---|
| Python | 71% |
| LLMs | 66% |
| RAG | 40% |
| AWS | 37% |
| Azure | 33% |
| LangChain | 25% |
| Google Cloud | 25% |
| PyTorch | 23% |
| SQL | 19% |
| Observability | 19% |
| Docker | 18% |
| Vector databases | 18% |
| TensorFlow | 17% |
| Kubernetes | 16% |

It reports no figure for evals, agents or fine-tuning. That may reflect how it groups
skills, so it neither confirms nor contradicts the 390-posting study on those three.

What follows from this:

- **Evals are a strong bet, on limited evidence.** They appear in 56% of postings in
  the 390-posting study, and portfolio guides call an eval suite the rarest thing in a
  candidate's repository. The 3,449-posting sample does not measure them. It names
  vector databases, MLOps, observability and distributed systems as the skills that
  carry a pay premium.
- **Frameworks matter less than the workflow, but they are not rare.** The 10% row
  comes from the smallest study. LangChain alone is at 25% in the 3,449-posting sample.
- **Fine-tuning and PyTorch still appear** in a quarter to a third of postings, which
  justifies one LoRA lesson. Training from scratch, deep ML math and TensorFlow are the
  items the study says to skip.
- **AWS and Azure are close** (37% and 33%). AWS first is still the right choice here.
  Describe each design in terms that carry over to another cloud.
- **`asyncio` counts as part of advanced Python** in the roadmap built on that study.

### Experience bar

The 390-posting study found about 1% of postings were junior, and the median asked for
5 years' experience. The 3,449-posting sample found 6% entry level, 54% mid level and
40% senior or above; it counts a posting as mid level when the title gives no signal.
The 390-posting study describes AI engineering as a role people move into from software
engineering, not one they start in.

Forward-deployed engineer and solutions engineer postings grew sharply through 2025 and
2026. Lightcast counted more than ten times as many forward-deployed postings in
January to August 2026 as in the same months of 2025. Indeed counted 5,330 in April
2026 against 643 a year earlier. Both start from a small base. These roles value
consulting, communication and domain knowledge alongside Python. No source gave hiring
rates by background, so treat that fit as plausible, not proven.

### Production skills

| Skill | What it means | Where it sits in the curriculum |
|---|---|---|
| LLM observability | A trace per request with a span per step: model, prompt version, latency, tokens. Tools named most often are Langfuse, LangSmith, Arize Phoenix and OpenTelemetry | Milestone 11 (added step) |
| Guardrails and security | OWASP published a 2026 Top 10 for LLM Applications, with prompt injection still first and excessive agency rising, plus a Top 10 for Agentic Applications | Lesson 7.4 (added step) |
| Agent protocols | MCP is the standard for tool access. A2A is emerging for agent-to-agent coordination; awareness is enough for now | Lesson 7.3 |
| Cost and latency control | Token budgets, prompt caching, model routing, p95 latency, cost per successful result | Milestone 11 |
| Infrastructure as code | Terraform or AWS CDK | Lesson 10.1 (added step) |
| Context engineering | Deciding what goes into the prompt and what stays out | Milestone 2, Milestone 6 |

### MLOps and AI infrastructure roles

These postings ask for Kubernetes, Terraform, GPU operations and serving stacks such as
vLLM, Triton and TGI, usually with 3 to 4 or more years of platform experience. This is
a different track from application engineering. One serving project (project E) covers
the vocabulary without committing to it.

Kubernetes is not limited to these roles. It appears in 16% of the 3,449 AI engineer
postings, close to Docker's 18%. Know what it does and when a team needs it. Hands-on
practice can wait unless you aim at this track.

### Portfolio

Four things reviewers look for:

1. A README written like a product spec.
2. An eval report with named metrics.
3. A live URL.
4. Cost and latency numbers.

One real project with evals is worth more than several tutorial clones. A project a
reviewer cannot run is treated as one that does not work.

### Interviews

- Loops usually have four or five rounds: recruiter screen, technical screen, a
  take-home or live coding task (often "build an agent"), and an onsite weighted toward
  system design.
- System design now covers RAG pipelines, eval methodology and agent architecture more
  than classical distributed systems.
- Common questions: "The right document exists but the RAG answer is wrong. How do you
  debug it?" and "How do you evaluate retrieval and generation separately?" and "How
  would you decide a change is safe to ship?"
- Being able to answer detailed questions about your three strongest projects covers a
  large part of the loop.

## AWS path

### Certifications

Optional. They are most useful as a study outline.

| Certification | Notes |
|---|---|
| AWS Certified AI Practitioner | Foundational: AI, ML and generative AI concepts and the AWS AI services |
| AWS Certified Generative AI Developer – Professional (AIP-C01) | USD 300, 180 minutes, 75 questions. Out of beta, with standard registration open since March 2026. The closest match to an applied AI engineer role. AWS suggests 2 or more years building on AWS and 1 year of generative AI work, so take it after the AWS projects |
| AWS Certified Machine Learning Engineer – Associate | For the ML engineer track. The last day for the old version (MLA-C01) in English was 2026-09-28. Its replacement (MLA-C02) adds generative AI, agents and foundation models and opened as a beta in autumn 2026, so check the page before booking |

The Machine Learning – Specialty certification was retired on 2026-03-31.

AIP-C01 domains and weights:

| Domain | Weight | Closest milestones |
|---|---|---|
| Foundation model integration, data management and compliance | 31% | 2, 4, 6 |
| Implementation and integration | 26% | 5, 7, 10 |
| AI safety, security and governance | 20% | 7.4 |
| Operational efficiency and optimization | 12% | 11 |
| Testing, validation and troubleshooting | 11% | 8 |

### Services worth knowing

| Area | Services |
|---|---|
| Models | Amazon Bedrock: model access, Guardrails, Knowledge Bases, model evaluations, prompt caching |
| Agents | Bedrock AgentCore: Runtime, Gateway, Memory, Identity, Observability, Evaluations, Policy. The older Bedrock Agents service closed to new customers on 2026-07-30 |
| Vector storage | S3 Vectors, OpenSearch Service, Aurora with pgvector |
| Compute | Lambda, ECS on Fargate (ECS Express Mode is the quick start), EC2 for GPU work. App Runner closed to new customers on 2026-04-30 |
| Integration | API Gateway, Step Functions, EventBridge, SQS |
| Security | IAM, Secrets Manager, KMS |
| Operations | CloudWatch, X-Ray, Cost Explorer, AWS Budgets |
| Infrastructure as code | AWS CDK, CloudFormation, or Terraform |

## Second check, 2026-12-02

Each claim in this file and in the project briefs was checked against further sources.

### Confirmed

| Claim | Evidence |
|---|---|
| S3 Vectors suits a low-cost RAG build | Generally available since 2025-12-02, in 31 regions by 2026-03-31, and usable as the store behind a Bedrock Knowledge Base |
| Bedrock AgentCore is production-ready | Generally available since 2025-10-13. Evaluations followed on 2026-03-31 and Policy in March 2026 |
| AgentCore is the right target for an agent project | The older Bedrock Agents service closed to new customers on 2026-07-30. Bedrock models, Knowledge Bases and Guardrails are unaffected |
| Both OWASP lists exist | Top 10 for LLM Applications 2026, with prompt injection first. Top 10 for Agentic Applications for 2026, released 2025-12-09 |
| The Generative AI Developer – Professional exam is available | Out of beta, standard registration open since March 2026, 180 minutes |
| Forward-deployed roles are growing | Lightcast and Indeed figures in [Experience bar](#experience-bar) |
| Reviewers want an eval report, a live URL and a few deep projects | Consistent across sources, though all of them are blogs or course sellers |

### Corrected

| Earlier wording | What the second check found | Changed in |
|---|---|---|
| Deploy on ECS Fargate or App Runner | App Runner closed to new customers on 2026-04-30. AWS points new container workloads to ECS Express Mode | Services table, project A |
| Evals are the differentiator | Supported by one 390-posting study and by portfolio guides. The 3,449-posting sample does not measure evals | What employers ask for |
| Frameworks appear in few postings | LangChain is at 25% in the 3,449-posting sample | Summary, What employers ask for |
| About 1% of postings are junior | 6% entry level in the 3,449-posting sample | Experience bar |
| Kubernetes only matters for MLOps roles | 16% of AI engineer postings name it | MLOps and AI infrastructure roles |
| The ML Engineer – Associate update was in beta | The old version's last day was 2026-09-28 | Certifications |

### Are there better projects?

No better set turned up. The seven projects in the brief match what postings and
portfolio guides ask for. A generic project cannot offer a real problem with real data,
so four projects based on work at RosaBio were added to the brief as extra options
(projects H to K).

Two published results support those four. AWS has described a genomics design in which
pipeline results sit in tables, Athena queries them and an agent on AgentCore turns
questions into SQL. A 2025 preprint found that an open model extracted cell-line names
from public sample records with about 92% accuracy and 93% coverage, against 90% and
72% for an established rule-based tool.

## Sources

Market and skills:

- [AI Engineer Roadmap 2026: What 390 Job Postings Actually Require](https://dev.to/ali_82f3409ed625e8ba8515b/ai-engineer-roadmap-2026-what-390-job-postings-actually-require-3jdo)
- [AI Engineer in 2026 (4,155 postings)](https://interviewstack.io/blog/how-ai-is-changing-ai-engineer-2026)
- [AI Engineer Skills 2026: 198 companies](https://aijobprep.app/ai-engineer-skills)
- [Masai AI engineer roadmap](https://www.masaischool.com/resources/ai-engineer-roadmap)
- [KDnuggets: Roadmap to Becoming an LLM Engineer in 2026](https://www.kdnuggets.com/the-roadmap-to-becoming-an-llm-engineer-in-2026)
- [KDnuggets: LLMOps in 2026, the 10 tools](https://www.kdnuggets.com/llmops-in-2026-the-10-tools-every-team-must-have/)
- [Scaler: 10 agentic AI skills](https://www.scaler.com/topics/agentic-ai-skill/)
- [The New Stack: why the forward deployed engineer is tech's hottest job](https://thenewstack.io/why-the-forward-deployed-engineer-is-techs-hottest-job/)
- [Mirantis AI infrastructure engineer posting](https://jobs.insightpartners.com/companies/mirantis/jobs/86744591-ai-infrastructure-platform-operations-engineer-remote-in-the-us)
- [AI Engineer Skills Companies Want in 2026 (3,449 postings)](https://dev.to/gnana_6392e836fd500a957dc/ai-engineer-skills-companies-want-in-2026-3449-posting-analysis-5f9l)
- [KDnuggets: The AI Skills That Actually Show Up in Job Postings Right Now](https://kdnuggets.com/the-ai-skills-that-actually-show-up-in-job-postings-right-now)
- [Fortune: forward deployed engineers, Lightcast figures](https://fortune.com/2026/09/03/forward-deployed-engineers-fast-growing-six-figure-silicon-valley-job-integrate-ai-with-customers-tech-careers-palantir/)
- [KDnuggets: Forward Deployed Engineer, hottest new career or consulting with a better title?](https://kdnuggets.com/forward-deployed-engineer-ais-hottest-new-career-or-consulting-with-a-better-title)

Security:

- [OWASP GenAI Security Project: 2026 Top 10 for LLM Applications](https://genai.owasp.org/announcement/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/)
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)

AWS:

- [AWS Certified Generative AI Developer – Professional](https://aws.amazon.com/certification/certified-generative-ai-developer-professional/)
- [AIP-C01 exam guide](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01.html)
- [AWS Certified Machine Learning Engineer – Associate](https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/)
- [AWS Certified AI Practitioner](https://aws.amazon.com/certification/certified-ai-practitioner)
- [What is Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [AgentCore release notes](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html)
- [freeCodeCamp: serverless RAG on AWS that scales to zero](https://www.freecodecamp.org/news/how-to-build-a-serverless-rag-pipeline-on-aws-that-scales-to-zero/)
- [AWS Builder Center: AgentCore lab](https://builder.aws.com/content/3LgGbYOfirrWobdWMiic9GWU2GH/from-llm-to-ai-agent-my-agent-core-lab)
- [AWS App Runner availability change](https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html)
- [Amazon Bedrock Agents Classic maintenance mode](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html)
- [Amazon S3 Vectors is generally available](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-s3-vectors-generally-available)
- [Amazon S3 Vectors expands to 17 more regions](https://aws.amazon.com/about-aws/whats-new/2026/03/s3-vectors-expands-17-regions)
- [Amazon Bedrock AgentCore is generally available](https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available)
- [AgentCore Evaluations is generally available](https://aws.amazon.com/about-aws/whats-new/2026/03/agentcore-evaluations-generally-available)
- [AWS expands its AI certification portfolio](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification)
- [Updates to AWS Certified Machine Learning Engineer – Associate (MLA-C02)](https://aws.amazon.com/blogs/training-and-certification/updates-to-aws-certified-machine-learning-engineer-associate-mla-c02/)

Genomics projects:

- [AWS: genomics variant interpretation with HealthOmics and Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/accelerating-genomics-variant-interpretation-with-aws-healthomics-and-amazon-bedrock-agentcore)
- [Extraction of biological terms from the BioSample database using large language models (preprint)](https://sciety.org/articles/activity/10.1101/2025.02.17.638570)

Portfolio and interviews:

- [What applied-AI engineer interviews test in 2026](https://www.techinterview.org/post/3233476824/ai-engineer-interview-rag-agents-evals/)
- [The AI Portfolio: what "built with AI" means in 2026 interviews](https://www.techinterview.org/post/3233475399/ai-portfolio-built-with-ai-2026-interviews/)
- [Landed: projects to land an AI job](https://github.com/landedjobs/projects-to-land-an-ai-job)
