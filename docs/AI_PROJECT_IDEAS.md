# AI + AWS project ideas

Eleven projects that combine AI engineering with cloud infrastructure, written on
2026-12-02. Projects A to D extend the Quote Assistant in this repository. Projects E to
G are new and smaller. Projects H to K are extra options based on genomics work at
RosaBio, and they follow their own rules. The research behind the choices is in
[`AI_CAREER_RESEARCH.md`](AI_CAREER_RESEARCH.md).

Since 2026-12-02 the main project is the Aviation Quote Inbox in
`~/projects/Quote-Inbox-AI`. Its roadmap covers projects A and B as stages 13 and 10,
and offers D, E, F and G as optional extensions in stage 14. Read "Quote Assistant"
below as that project.

These are briefs, not solutions. You write the implementation, as in the rest of the
project.

## Before any of them

- **Set an AWS budget alarm first.** Lesson 10.1 already requires this.
- **Define every resource in code** (Terraform or AWS CDK; choose one), so one command
  creates the project and one removes it.
- **Tear down after each session.** GPU instances and OpenSearch Serverless bill while
  idle. Lambda, API Gateway and S3 Vectors cost close to nothing at demo volume, but
  check current pricing before you start.
- **Use fictional data only** in anything public.
- **Keep the domain rules in Python or SQL.** Part number, condition, currency and
  sale-basis matching, stock checks and arithmetic never move into a model or an agent.

## What each finished project should show

Reviewers look for the same four things in every project:

1. A README written like a product spec: the problem, the design, the limits.
2. An eval report with named metrics and the test-set size.
3. A live URL or a recorded demo, plus the command that deploys it.
4. Cost and latency numbers from your own measurements.

## Suggested order

| Order | Project | Depends on | Size |
|---|---|---|---|
| 1 | B. Eval gate in CI | Lesson 4.4 (done) | Small |
| 2 | A. Quote Assistant on AWS | Milestones 9 and 10 | Medium |
| 3 | F. LoRA fine-tune | Lesson 12.1 (done), lesson 12.4 | Small |
| 4 | C. Serverless RAG | Milestone 6 | Medium |
| 5 | D. Quote agent on AgentCore | Milestone 7 | Large |
| 6 | E. Self-hosted inference | Lesson 12.3 | Medium |
| 7 | G. Document intake pipeline | Lesson 4.3 | Medium |

A, B and F are scheduled inside the 24-week calendar (lessons 10.1, 10.2 and 12.4).
C, D, E and G form the optional second-project track after Milestone 13.

Extra options, for after the 24 weeks. Build them in this order if you build more than
one:

| Order | Project | Depends on | Size |
|---|---|---|---|
| 1 | H. Study setup extraction | Milestone 4 (done), Milestone 8 | Small |
| 2 | I. Run triage agent | Milestone 7 | Large |
| 3 | J. Evidence notes with citations | Milestone 6 | Medium |
| 4 | K. Questions over results | Milestones 3 and 7 | Medium |

H, I and J each prove a skill an earlier project also proves, on a real problem: H
uses the extraction and eval skills behind B, I matches D, and J matches C. K adds
text-to-SQL, which none of A to G covers.

---

## A. Quote Assistant on AWS

**Goal.** The existing API, running in AWS, reachable at a URL, with a hosted model you
can swap for the local one.

**Architecture.**

- The FastAPI app in a container, on ECS Fargate. ECS Express Mode is the simpler
  start. App Runner closed to new customers in April 2026, so do not plan around it.
- A Bedrock model called through a new adapter that returns the same types as
  `extract_quotes` in `quote_assistant/model.py`.
- SQLite on a persistent volume to start. Moving to a managed database is a later step.
- An IAM role that allows only the one model call the app makes.
- Secrets in Secrets Manager or the task's environment, never in the image.
- Logs in CloudWatch.

**Reuses.** `quote_assistant/api.py`, the Milestone 9 Dockerfile, `evals/run_eval.py`
to compare the Bedrock model with `qwen3.6:35b`.

**Skills it proves.** Docker, infrastructure as code, IAM, swapping a model provider
behind an interface, deployment and rollback.

**Deliverables.** The live URL, the infrastructure code, an eval table with the Bedrock
model added to `docs/MODEL_COMPARISON.md`, and `docs/DEPLOYMENT.md` covering config,
storage, health check, cost and rollback.

**Questions to answer before building.**

- Where does the model run, and where does the app run? What crosses the network?
- What happens to the quotes when the container restarts?
- Which single IAM permission does the app need for the model call?

---

## B. Eval gate in CI

**Goal.** A pull request cannot merge if it makes extraction worse.

**Architecture.**

- A GitHub Actions workflow that runs the unit tests, then the eval set.
- The runner has no GPU, so the eval calls a hosted model, with the key in GitHub
  secrets and a small fixed subset of cases to control cost.
- The job compares held-out accuracy with the last recorded result and fails on a drop.

**Reuses.** `evals/run_eval.py`, `evals/expected.json`, the results format in
`evals/results/`.

**Skills it proves.** Evals as regression tests, CI/CD, handling secrets, reasoning
about cost per run.

**Deliverables.** The workflow file, one pull request that the gate blocked, and a note
on what one run costs.

**Questions to answer before building.**

- Model output varies between runs. How large a drop counts as a real regression?
- Which cases belong in the gate, and why not all of them?

---

## C. Serverless RAG over supplier documents

**Goal.** Answer policy questions with cited passages, and show by measurement which of
three retrieval designs is best for this data.

**Architecture.**

- Ingest: a document lands in S3, a Lambda function chunks it, a Bedrock embedding model
  embeds the chunks, and the vectors go to S3 Vectors with supplier, version and page
  as metadata.
- Query: API Gateway calls a Lambda function that embeds the question, searches, and
  asks a Bedrock model to answer from the retrieved passages only.
- Comparison: the same questions against (1) your Milestone 6 Qdrant build, (2) this
  design, and (3) a managed Bedrock Knowledge Base.

**Reuses.** The Milestone 6 chunking and source-reference design, and the Milestone 8
retrieval test set (ten answerable questions and two with no answer).

**Skills it proves.** RAG, embeddings, vector stores, serverless design, evaluating
retrieval and generation separately, cost per query.

**Deliverables.** A table with top-three hits, supported citations, declined questions,
p95 latency and cost per query for all three designs, and a recommendation.

**Questions to answer before building.**

- For a wrong answer, how will you tell whether the search or the answer failed?
- What does the managed Knowledge Base hide from you, and does that matter here?
- What must be true for a reimported document not to create duplicate passages?

---

## D. Quote agent on AgentCore

**Goal.** The bounded agent from Milestone 7, deployed on a managed agent runtime, with
guardrails, traces and a security review.

**Architecture.**

- The agent on Bedrock AgentCore Runtime. The older Bedrock Agents service closed to
  new customers in July 2026, so AgentCore is the supported path.
- Your Milestone 7.3 MCP server exposed through AgentCore Gateway, so the agent reaches
  quote lookup and policy search as tools.
- Bedrock Guardrails on input and output.
- Traces in AgentCore Observability, and scored runs in AgentCore Evaluations.
- A red-team pass against the OWASP Top 10 for LLM Applications (2026) and the OWASP
  Top 10 for Agentic Applications.

**Reuses.** The Milestone 7 tool allow-list and argument validation, the 7.4
prompt-injection document, and the fixed-workflow comparison.

**Skills it proves.** Agents, MCP, guardrails, tracing, agent evaluation, AI security.

**Deliverables.** One trace walked from question to citation, a table marking each
OWASP risk as handled, not applicable or open, and a comparison with the fixed workflow
on correctness, tool calls, latency and cost.

**Questions to answer before building.**

- Who picks a tool, and who authorizes it? Where is that enforced?
- Which tool could do the most damage if the model were tricked, and what limits it?
- Why does the run stop?

---

## E. Self-hosted inference on a GPU instance

**Goal.** Serve an open-weight model yourself and find out when that beats a hosted API.

**Architecture.**

- vLLM serving a quantized Qwen model on a single EC2 GPU instance, behind its
  OpenAI-compatible endpoint.
- A load test at several concurrency levels.
- The same eval set run against this endpoint, the local Ollama model and Bedrock.

**Reuses.** The model adapter, `evals/run_eval.py`, and the lesson 12.3 measurements of
quantization levels.

**Skills it proves.** Quantization, inference engines, model serving under load,
GPU cost reasoning. This is the one project aimed at the MLOps side.

**Deliverables.** A table with tokens per second, time to first token, p95 latency,
accuracy and cost per million tokens for each option, and the break-even request volume
where self-hosting becomes cheaper.

**Questions to answer before building.**

- How much GPU memory does the model need at each quantization level?
- What does the instance cost per hour, and how many hours will the experiment take?
- What happens to latency when requests arrive faster than the GPU can serve them?

---

## F. LoRA fine-tune for extraction

**Goal.** Find out whether fine-tuning a small model beats a good prompt on quote
extraction, and write down when you would not fine-tune.

**Architecture.**

- A LoRA adapter trained with `peft` on the small model from lesson 12.1.
- Training on the dev emails only. Scoring on the held-out emails only.
- Local first. QLoRA on the GPU workstation is an optional second step.

**Reuses.** `experiments/hf_practice.py`, the emails in `evals/emails/`, and
`evals/run_eval.py` for scoring.

**Skills it proves.** Fine-tuning, PyTorch, train and held-out discipline, spotting
overfitting, and the judgment to choose between a prompt, retrieval and fine-tuning.

**Deliverables.** Held-out scores for the base model, the adapter and the prompt-only
`qwen3.6:35b` baseline, and a one-page decision note.

**Questions to answer before building.**

- With a few dozen training examples, what result would tell you the model memorized
  them?
- Which problems does fine-tuning fix that retrieval cannot, and the reverse?

---

## G. Document intake pipeline

**Goal.** An event-driven pipeline that turns uploaded supplier documents into
validated records, with every value traceable to its page.

**Architecture.**

- Upload to S3 raises an event. EventBridge or SQS hands it to a Step Functions
  workflow.
- Steps: extract text (`pypdf` for text PDFs, Textract for scans), extract fields with
  a model, validate with the Pydantic schema, then store the record or send it to
  review.
- A dead-letter queue for failures, and an idempotency key so a retry never stores the
  same document twice.

**Reuses.** `quote_assistant/extraction.py`, the `review_quotes` design from lesson 4.2,
and the lesson 4.3 PDF work. Parts certificates and release documents are a natural
aviation dataset, using fictional documents.

**Skills it proves.** Data engineering, event-driven design, retries and idempotency,
human review for uncertain values.

**Deliverables.** A diagram of the workflow, a run that shows one document stored, one
sent to review and one failed and recovered, and the cost per document.

**Questions to answer before building.**

- What makes two uploads "the same document"?
- Valid structure does not prove a value matches the source. Where is that checked?
- Which step is slowest, and does it need to be synchronous?

---

## RosaBio projects (H to K)

Four projects based on a genomics pipeline that runs on AWS. They use the same skills as
the projects above, on a real problem with real data. They are extra options, not part
of the 24-week calendar.

### Rules for all four

These replace the "fictional data only" rule above.

- **Get approval first.** Each project is built at work, in the work AWS account, after
  your manager agrees to it.
- **Data stays in the account.** Genomic data and result tables never leave it. Model
  calls go to Bedrock in that account, never to an outside API.
- **Publish a write-up, or a copy on public data.** The public version is either a
  report with the design and the metrics, or a copy that runs only on public study
  records from GEO and SRA. No private code, settings files, results or resource names
  go into a public repository, including this one.
- **Exact work stays in code or SQL.** Matching, counts and thresholds never move into
  a model. Every tool an agent can call is read-only.
- **Never invent a value.** When the model cannot find something, the output says so
  and the case goes to a person.

---

## H. Study setup extraction

**Goal.** Given a public study accession, propose the settings a person fills in by
hand before a run, with every proposed value checked against the study's own records.

**Architecture.**

- Input: the study's public sample records from GEO or SRA.
- A model proposes the settings as a Pydantic object: which column holds the label,
  which values count as positive and negative, which column identifies the patient,
  whether the study is bulk or single-cell, and the chemistry version.
- Code checks the proposal: the columns exist, the values occur in them, and each class
  has enough samples. A proposal that fails goes to review with the reason.
- The settings files people have already written are the answer key for the eval.

**Reuses.** The extract, validate and review design from lesson 4.2, `evals/run_eval.py`
and its held-out split, and the Milestone 8 eval work.

**Skills it proves.** Structured extraction, validation of model output against the
source, evals on a real test set far larger than 22 emails.

**Deliverables.** The count of usable answer-key cases, per-field accuracy on a
held-out set over repeated runs, the share of cases sent to review, the cost per study,
and a list of the failure types you found.

**Questions to answer before building.**

- How many existing settings files have a label setup you can use as an answer? Count
  them first; the project depends on it.
- Two people could pick different label columns for the same study. When is a proposal
  that differs from the answer key still correct?
- Which wrong setting would be the most expensive to miss, and which check catches it?
- What goes into the public copy, and what stays at work?

---

## I. Run triage agent

**Goal.** An agent that answers "why did this run fail?" and "which runs finished with
samples missing?" from the status files and logs each run leaves behind.

**Architecture.**

- An MCP server with a few read-only tools: list runs, read a run's status, search a
  run's log, read its resource summary.
- A bounded agent on Bedrock AgentCore Runtime that reaches those tools through
  AgentCore Gateway.
- An IAM role that can read the status and log locations and nothing else.
- Sample counting done in code: the tool compares samples in with samples out and
  returns the numbers. The agent reports them and does not count.
- Traces in AgentCore Observability.

**Reuses.** The Milestone 7 tool allow-list, argument validation and stop conditions,
the 7.4 prompt-injection test, and project D's design if you built it.

**Skills it proves.** Agents, MCP, least-privilege IAM, tracing, AI security on a
system with real data behind it.

**Deliverables.** An eval set of past runs whose cause is already known, the share the
agent diagnoses correctly, one trace walked from question to evidence, the IAM policy,
and the OWASP table from project D filled in for this agent.

**Questions to answer before building.**

- Log text is untrusted input. What could a line in a log make the agent do, and what
  stops it?
- Which answers need a number from code, and which can the model write in its own
  words?
- A run can end "successfully" with most of its samples missing. How does the tool
  detect that when the status file says the run completed?
- Would a fixed workflow answer these two questions as well as an agent does?

---

## J. Evidence notes with citations

**Goal.** For each sequence a model selects, a short note on what public sources say
about its gene and known variants, where every claim cites the passage it came from.

**Architecture.**

- Input: the gene names and public variant identifiers already attached to the selected
  sequences.
- Retrieval over public text only: ClinVar and dbSNP summaries and PubMed abstracts.
  Licensed sources stay out.
- A model writes the note from the retrieved passages and attaches a citation to each
  sentence.
- Code checks each citation: the passage exists, and the identifier in the sentence
  appears in the passage.

**Reuses.** The Milestone 6 chunking, retrieval and citation work, and the Milestone 8
test-set design with answerable and unanswerable questions.

**Skills it proves.** RAG, citation checking, telling a retrieval failure from an
answer failure, working within data licences.

**Deliverables.** Retrieval scores and answer scores reported separately, the share of
sentences whose citation passes the check, examples where the right answer is "nothing
is known", and the cost per note.

**Questions to answer before building.**

- What should the note say when no public source mentions the variant?
- A citation can point to a real passage that does not support the sentence. How do you
  measure that?
- Which sources may you store and redistribute, and which may you only query?
- The note explains evidence. It gives no clinical advice. Where is that limit enforced?

---

## K. Questions over results

**Goal.** Plain-language questions over the pipeline's result tables, answered by SQL
the model writes and the database runs. This one is internal only.

**Architecture.**

- The result tables registered as tables that Athena can query.
- A model turns a question into one SQL statement. Code checks the statement before it
  runs: read-only, only the allowed tables and columns, a row limit.
- Athena runs it. The answer shows the SQL and the rows beside the model's summary.
- An IAM role that can query those tables and nothing else.

**Reuses.** The Milestone 3 SQL work and parameterized queries, the Milestone 7 argument
validation, and the rule that arithmetic stays in SQL.

**Skills it proves.** Text-to-SQL, guardrails on generated code, evals with exact
expected answers, access control on protected data.

**Deliverables.** An eval set of questions with known answers, the share answered
correctly, the share of statements the check rejected and why, latency, and the cost
per question.

**Questions to answer before building.**

- The model writes SQL from a user's words. What is the worst statement it could write,
  and which check stops it?
- How do you know an answer is right when the SQL runs without an error?
- Who may ask which questions, and where is that enforced?
- Which questions should the system refuse to answer?
