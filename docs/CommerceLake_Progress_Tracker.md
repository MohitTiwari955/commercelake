# CommerceLake — Progress Tracker (AWS Edition)

**Version:** 1.0  
**Last updated:** 28 November 2026  
**Purpose:** Operational checklist. This file is intentionally shorter than the Blueprint and Project Context.

## How to use this tracker

Statuses:
- **Complete / Verified:** actual output or test evidence exists.
- **In progress:** implementation exists, but acceptance criteria are not fully met.
- **Pending:** not yet started or no execution evidence exists.
- **Blocked:** a known issue prevents progress.
- **Optional:** not required for the initial release.

Never mark a task complete merely because an AI assistant generated code or described the expected result.

---

## UPDATE — 28 NOVEMBER 2026 (read this first; it supersedes older status below)

**Local PySpark Bronze and Silver: COMPLETE per the previous chat's handover** (reported: commit `548cefb`, 38 tests passing, clean git tree, Spark output matching the Pandas answer key). This was not re-run in the AWS chat, so recheck `git status` and `git log --oneline -10` before the next commit. Older sections below that call the Spark Silver job "pending" or "next" describe the state before that completion.

**AWS foundations (Phase 3): essentially complete; details in `docs/aws_setup.md`.**
- Account `commercelake-dev` created with the advanced sign-up (to choose ap-south-1 and keep full IAM control). Free plan: $120 credits remaining and 181 days left on 28 Nov 2026 (ends about 28 May 2027). Upgrading to Paid is irreversible.
- Never enable IAM Identity Center or create an AWS Organization on this account: that would auto-upgrade the Free plan and expire the credits.
- Root user MFA and IAM-user MFA: user-reported. Daily user: IAM user `commercelake-admin` (console only, no access keys, AdministratorAccess for now; narrow it in the Glue/S3 phase).
- CLI: AWS CLI 2.42.5 in Ubuntu, profile `commercelake` via `aws login --remote` (verified identity: `user/commercelake-admin`).
- Budgets: existing $100/month budget (alerts at actual 85%, forecast 100%, actual 100%) plus a user-reported $10/month early-warning budget.
- S3: one private bucket in ap-south-1 (verified: location, all four Block Public Access settings on, SSE-S3 AES256). Round-trip test passed: `kz_sample_5000.csv` uploaded under `raw/_sandbox/` and downloaded with an identical SHA-256.
- Not yet done: scripted (boto3) upload with manifest, least-privilege IAM policies, Mumbai availability checks for Glue/Lake Formation/Athena/Bedrock/S3 Vectors on this Free plan, final tracker tick-off after commit.
- Cost rule unchanged: explain charges and get approval before creating any further billable resource.

---

## A. Foundations and reference pipeline

| Task | Status | Evidence |
|---|---|---|
| Git/GitHub repository | Complete | `commercelake` repo |
| Python project structure and venv | Complete | Windows `.venv` and Linux `.venv-linux` |
| Electronics data downloaded | Complete | `kz.csv` |
| Full data profiling | Complete | `CommerceLake_Profiling.pdf`, `docs/data_findings.md` |
| Manifest and SHA-256 | Complete | SHA-256 recorded in Project Context |
| Pandas Bronze | Complete | 2,633,521 rows; 11 parts |
| Pandas Silver | Complete | 2,633,521 Silver; 0 quarantine |
| Pandas tests | Complete | 22 passed |
| Pandas reconciliation | Complete | Flags and row accounting match |

## B. Local environment

| Task | Status | Evidence |
|---|---|---|
| WSL2 Ubuntu 24.04 | Complete | Installed on D: |
| VS Code WSL connection | Complete | WSL remote environment |
| Python 3.12.3 / Java 17 | Complete | Version checks |
| PySpark 4.1.3 | Complete | Local Spark session works |
| Spark DataFrame aggregation | Complete | Result 1,600 |
| Spark CSV/Parquet smoke test | Complete | 2,633,521 CSV rows; 4-row Parquet round trip |
| Git LF policy and ignore rules | Complete | `.gitattributes`, `.gitignore` |
| GitHub sync for setup changes | Complete | commits reported in handover; recheck current log |

## C. PySpark Bronze and Silver migration — COMPLETE PER PRIOR-CHAT HANDOVER (rows below are the 25 Nov snapshot)

### Bronze

| Task | Status | Acceptance evidence |
|---|---|---|
| Read raw CSV with Spark | Complete | 2,633,521 rows |
| Count raw line fields | Complete | 431,954 six-field; 2,201,567 eight-field |
| Build Bronze-shaped Spark DataFrame | Complete | Row numbering and fields correct |
| Write Spark Bronze Parquet | Verified | Existing output folder inspected |
| Compare Spark Bronze to Pandas Bronze | Complete / Verified | 2,633,521 matched; 0 differences |
| Spark Bronze unit tests | Pending / recheck | Test file was provided; execution output not present |
| Commit and push all Spark Bronze source files | Pending / recheck | Inspect `git status` and log |

### Silver

| Task | Status | Acceptance evidence |
|---|---|---|
| Implement Spark Silver cleaning | Complete / validated | Flags and counts match baseline |
| Realign six-field rows | Validated | 431,954 |
| Placeholder timestamps | Validated | 19,631 |
| Zero-price flags | Validated | 3,842 |
| Uncatalogued flags | Validated | 431,954 |
| Whole-dataset exact-repeat flag | Complete / validated | 675; row 1 false / row 2 true |
| Build full Spark Silver output job | In progress | Code supplied; run output not yet available |
| Write Silver Parquet and summary JSON | Pending | Verify actual files and summary |
| Quarantine output and row accounting | Pending | Must execute full job |
| Second-run skip/replay behaviour | Pending | Run the same job twice |
| Full Silver vs Pandas Silver reconciliation | Pending | Null-safe comparison by source row |
| Spark Silver unit/integration tests | Pending | Tests must be created and run |
| Documentation, commit and push | Pending | After tests and reconciliation |

**PySpark Silver phase exit criteria**
- Full job executes and writes output successfully.
- Silver + quarantine equals Bronze.
- Actual counts match the answer key or every discrepancy is explained.
- Whole-dataset repeat semantics remain correct across partitions.
- Independent output comparison is complete.
- Tests pass.
- Work is documented, committed and pushed.

## D. AWS-native target stack

These are decisions, not completed deployments.

| Capability | Selected technology | Status |
|---|---|---|
| Cloud object storage | Amazon S3 | Pending |
| Managed Spark ETL | AWS Glue 6.0 | Pending |
| Table format | Apache Iceberg v2 | Pending |
| Columnar files | Parquet | Selected; already used locally |
| Metadata catalog | AWS Glue Data Catalog | Pending |
| Governance | AWS Lake Formation + IAM | Pending |
| SQL engine | Amazon Athena | Pending |
| Transformations | dbt Core + dbt-athena | Pending |
| Orchestration | Apache Airflow | Pending |
| Local Airflow environment | Docker Compose | Pending |
| Managed orchestration | Amazon MWAA | Optional |
| Monitoring | Amazon CloudWatch | Pending |
| RAG | Amazon Bedrock Knowledge Bases | Pending |
| Vector storage | Amazon S3 Vectors | Pending |
| Embeddings | Titan Text Embeddings V2 (proposed) | Pending |
| Interface | Streamlit | Pending |
| CI/CD | GitHub Actions | Pending |

## E. Future milestones

### Phase 1 — AWS foundation and S3
- [x] Verify AWS account access and security. (Free plan, advanced sign-up, 28 Nov 2026)
- [x] Enable MFA and secure root account. (user-reported)
- [x] Create budget alerts and review costs. (existing $100 budget inspected; $10 early-warning budget user-reported)
- [ ] Verify Mumbai region service availability and quotas.
- [ ] Configure IAM least-privilege access. (partial: admin IAM user exists; narrower policies come with Glue/S3 work)
- [x] Create S3 bucket/prefixes after explicit approval. (one private bucket, ap-south-1; only raw/_sandbox/ used so far)
- [x] Test upload, list, read and checksum. (SHA-256 match, 28 Nov 2026)

### Phase 2 — Glue and Iceberg
- [ ] Validate AWS Glue 6.0 runtime (Spark 4.1.1, Python 3.13, Java 17).
- [ ] Validate project dependencies and code compatibility.
- [ ] Configure Glue Catalog and Lake Formation.
- [ ] Write an Iceberg v2 test table.
- [ ] Read it with Spark and Athena.
- [ ] Port Bronze/Silver cloud jobs.
- [ ] Test schema evolution, snapshots, replay and compaction.

### Phase 3 — 285M multi-category events
- [ ] Reconfirm source terms, monthly sizes and schemas.
- [ ] Download/process one month first.
- [ ] Build manifests and deterministic source identity.
- [ ] Ingest to Bronze incrementally.
- [ ] Build Silver quality/quarantine.
- [ ] Build sessionization and documented event metrics.
- [ ] Add synthetic late-arrival/replay tests separately.

### Phase 4 — Gold and dbt
- [ ] Declare fact grains.
- [ ] Build source-aware dimensions and facts.
- [ ] Configure dbt-athena.
- [ ] Build staging/intermediate/marts.
- [ ] Add dbt tests and documentation.
- [ ] Reconcile Gold with Silver.

### Phase 5 — Airflow and operations
- [ ] Docker Compose Airflow environment.
- [ ] Airflow DAG for Glue and dbt.
- [ ] Retries, timeouts, failure handling.
- [ ] CloudWatch logging/metrics.
- [ ] Failure/recovery demonstration.
- [ ] Evaluate MWAA only if cost is justified.

### Phase 6 — RAG Copilot
- [ ] Curate data dictionary, glossary, architecture and runbooks.
- [ ] Build heading-aware Markdown chunker.
- [ ] Add metadata and document hashes.
- [ ] Configure Bedrock Knowledge Base + S3 Vectors.
- [ ] Implement retrieval with citations.
- [ ] Implement allowlisted read-only Athena SQL.
- [ ] Implement hybrid RAG + SQL routing.
- [ ] Create 30–50 evaluation questions.
- [ ] Evaluate retrieval, answer correctness and abstention.

### Phase 7 — Application and portfolio release
- [ ] Streamlit chat/analytics/pipeline interface.
- [ ] Pytest, Spark, dbt, Airflow and RAG tests.
- [ ] GitHub Actions CI.
- [ ] Architecture diagram and ERD.
- [ ] README, source register, dictionary and KPI glossary.
- [ ] Runbooks, security review and cost guide.
- [ ] Genuine screenshots and demo.
- [ ] Portfolio release tag.

---

## F. Engineering and cost guardrails

- Keep raw data and generated Parquet out of Git.
- Keep `.venv/` and `.venv-linux/` out of Git.
- Never commit credentials, access keys or tokens.
- Keep the two REES46 source systems isolated.
- Mark synthetic records clearly and exclude them from observed KPIs.
- Do not claim a service was deployed unless a real deployment and test occurred.
- Obtain explicit approval before creating paid AWS resources.
- Configure billing alerts and cleanup/teardown instructions.
- Prefer short-lived compute and small validation partitions.
- Keep one primary Spark engine and one primary orchestrator in the initial architecture.

## G. Next action (SUPERSEDED 28 Nov 2026 — see update block at top)

**Finish the local PySpark Silver output job and full validation.**

First inspect:
```bash
cd /mnt/d/commercelake
source .venv-linux/bin/activate
git status
git log --oneline -10
```

Then verify the existence of `spark_silver_job.py` and `run_silver_spark.py`, run the full Spark Silver job, inspect outputs and summary JSON, compare with Pandas Silver, add tests, and commit/push only after all checks pass.

Do not start AWS provisioning until local PySpark Bronze and Silver are complete.
