# CommerceLake — Project Context (AWS Edition)

**Document role:** Current-state handover for Claude and other AI coding assistants  
**Architecture version:** 3.0 — AWS-native  
**Last reconciled:** 28 November 2026  
**Repository:** https://github.com/MohitTiwari955/commercelake  
**Local project:** `D:\commercelake` (Windows) / `/mnt/d/commercelake` (Ubuntu/WSL)

> Read this file and `CommerceLake_Project_Blueprint_v3_AWS.md` before making changes. This is a continuation of an existing project. Do not restart it, rewrite completed layers, repeat environment installation, or treat proposed code as completed work.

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

## 0. First actions in a new chat

1. Read this file and the AWS Blueprint v3.
2. Give the user a short 3–4 line handover: what is complete, what is being worked on, and the next exact task.
3. Ask for fresh `git status` and `git log --oneline -10` before changing files. The user has reported commits beyond `12ce205`; the current repository state must be checked.
4. Continue from **Section 10 — Exact next task**. Do not restart PySpark Bronze.
5. Keep all cloud work local-first until the user explicitly approves creating AWS resources. Explain expected charges and cleanup before any paid resource is created.

### Evidence labels

- **VERIFIED IN USER-SHARED TERMINAL TRANSCRIPT:** output was pasted in the uploaded Claude conversation; treat as evidence, but still re-check files and current state before depending on it.
- **VERIFIED IN THIS CHAT:** user directly pasted the terminal output here.
- **USER-REPORTED:** user says the step occurred, without the output in the current evidence set.
- **CODE PROVIDED / RUN NOT SHOWN:** code was supplied, but no execution result is present.
- **PLANNED:** future work only.
- **UNKNOWN / RECHECK:** current repository state or exact output is not established.

Never convert PLANNED or CODE PROVIDED into VERIFIED just because code was generated.

---

## 1. Project purpose and the user's learning objective

CommerceLake is the user's first substantial Data Engineering project. Its purpose is to understand the **complete end-to-end Data Engineering workflow** and build a credible portfolio project.

The user uses AI-assisted development heavily. AI may generate Python, SQL, PySpark, tests, configuration and documentation. The user is primarily managing the project, running commands, inspecting results and learning what the components do. Do not imply that AI-generated code means the user independently authored or mastered it.

Teaching goals:
- Explain what engineering problem is being solved and why.
- Explain the role of each technology and how data moves through the system.
- Show inputs, transformations, outputs and failure cases.
- Help the user understand enough to review, modify and troubleshoot AI-generated code.
- Distinguish **AI-assisted implementation**, **executed and verified work**, **conceptual understanding**, and **independently demonstrated ability**.

Preferred teaching pattern:
1. Explain the concept in plain language with an analogy when useful.
2. Explain why it is needed in CommerceLake.
3. Give one small, sequential action.
4. Ask for the actual terminal output.
5. Interpret what the output proves and what it does not prove.
6. Only then proceed to the next step.

The user is a beginner in Data Engineering. Do not assume deep Python, Spark, Linux, cloud or infrastructure knowledge. Do not force memorisation of every API; emphasise architecture, logic, validation and debugging.

Practical habits:
- The user has occasionally pasted a script twice. When creating a new script, say **start with a new, empty file and paste once**. Give a line-count check (`wc -l path/to/file` in Linux).
- Clearly label commands as read-only or modifying.
- Never claim a command ran unless the user provides output.
- Predictions can be used as a learning prompt, but do not repeatedly block progress when the user skips one.
- The user sometimes switches between Windows PowerShell and Ubuntu Bash. Always state which shell a command belongs to.
- Use forward-slash paths in Python scripts for cross-platform compatibility.

---

## 2. Final project direction

**Project:** CommerceLake — AWS-Native Multi-Source E-commerce Lakehouse & RAG Copilot  
**Business scenario:** ShopSphere, a fictional e-commerce analytics platform.  
**Cloud:** AWS only for the target cloud deployment.  
**Core lakehouse:** Amazon S3 + AWS Glue + Apache Iceberg v2 + AWS Glue Data Catalog.  
**Analytics:** Amazon Athena + dbt Core using `dbt-athena`.  
**Orchestration:** Apache Airflow.  
**RAG:** Amazon Bedrock Knowledge Bases + Amazon S3 Vectors.  
**Application:** Streamlit.

The previous Azure/Databricks design is superseded. Do not reintroduce Azure, ADLS Gen2, Azure Databricks, Unity Catalog, Delta Lake, Databricks Workflows or Databricks AI Search into the active architecture unless the user explicitly changes the decision.

### Fixed architecture decisions

- Amazon S3: object storage and data lake.
- AWS Glue 6.0: target managed Spark/PySpark runtime for cloud ETL.
- Apache Iceberg **format version 2**: primary lakehouse table format.
- Parquet: underlying columnar data-file format.
- AWS Glue Data Catalog: table metadata/catalog.
- AWS Lake Formation + IAM: governance and permissions.
- Amazon Athena (engine version 3): primary serverless SQL query engine.
- dbt Core + `dbt-athena`: Gold transformations, tests and documentation.
- Apache Airflow: single primary orchestrator.
- Docker + Docker Compose: local Airflow development.
- Amazon MWAA: optional managed Airflow deployment only if justified by costs.
- Amazon CloudWatch: cloud logs and metrics.
- AWS CLI + Boto3: AWS development and automation.
- Amazon Bedrock Knowledge Bases + Amazon S3 Vectors: RAG retrieval.
- Amazon Titan Text Embeddings V2: proposed embedding model, subject to account/model access and regional verification.
- Streamlit: project interface.
- GitHub Actions: CI/CD.
- Pytest, PySpark tests and dbt tests: validation.

Do not add EMR Serverless, Redshift, Kinesis, Kafka, Step Functions or another competing primary engine/orchestrator to the initial release. Revisit only if a concrete requirement emerges.

### Managed runtime compatibility note

At the time this context was reconciled, AWS Glue 6.0 documentation lists Spark 4.1.1, Python 3.13 and Java 17, with Iceberg 1.11.0. Glue 6.0 supports Iceberg v2 and v3; v2 is the required format here because Athena currently cannot read Iceberg v3 tables. AWS Glue 6.0 defaults to Iceberg v2 unless explicitly configured otherwise. Verify runtime and adapter compatibility again before deployment.

Local development is currently Python 3.12.3, PySpark 4.1.3 and Java 17. Do not assume the local and Glue-managed runtimes are identical. Maintain a cloud compatibility test before moving production transformations to Glue.

### Region

Preferred initial region: `ap-south-1` (Mumbai), subject to a final service-by-service availability, pricing and quota check at deployment time. Amazon Bedrock Knowledge Bases, Titan Text Embeddings V2 and S3 Vectors have documented support in Mumbai as of this handover. Model availability and account access must still be checked in the user's AWS account.

---

## 3. Datasets and data integrity rules

Olist is not used.

### Primary source — REES46 Multi-Category E-commerce Behaviour

- Source: https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store
- Published period: October 2019 to April 2020.
- Published scale: approximately 285 million events across monthly files.
- Each row is a product-related user event.
- Fields include `event_time`, `event_type`, `product_id`, `category_id`, `category_code`, `brand`, `price`, `user_id`, `user_session`.
- Event types include `view`, `cart`, `remove_from_cart`, `purchase`.

### Secondary source — REES46 Electronics Purchase History

- Source: https://www.kaggle.com/datasets/mkechinov/ecommerce-purchase-history-from-electronics-store
- File used so far: `kz.csv`.
- Actual file: 298,649,047 bytes; SHA-256 `5ac5727e6830084806f051d2d09a72570367e2b2ee8d8f3ff9f8096ca72f07fe`.
- Actual data rows: 2,633,521.
- Fields: `event_time`, `order_id`, `product_id`, `category_id`, `category_code`, `brand`, `price`, `user_id`.
- One row is a purchased product line/event; multiple rows can belong to one order.

### Mandatory source rules

- These are distinct source systems. Do not join user, product, session or order IDs between them without a verified mapping.
- Include `source_system` in cross-source keys and dimensional models.
- Keep IDs as strings, not numeric measures.
- Do not commit raw datasets, customer-level records, credentials or secrets to GitHub.
- Preserve source attribution and re-check data-use terms before publication or redistribution.
- Do not claim the data contains payment settlement, shipping, returns, inventory or delivery details.
- Purchase-event value is not recognised revenue or fully accounted GMV. Do not call average purchase-event value “average order value.”
- The price currency is not established by the source material. Use “source price units” until verified.
- Any simulated CDC, streaming or late-arriving events must be labelled synthetic and kept separate from observed events.

---

## 4. Verified electronics dataset findings — answer key

These figures are the reference values for the existing Pandas implementation and the Spark migration.

| Measure | Verified value |
|---|---:|
| Source data rows | 2,633,521 |
| Eight-field rows | 2,201,567 |
| Six-field rows | 431,954 |
| Placeholder timestamp `1970-01-01 00:33:40 UTC` | 19,631 |
| Exact repeated business rows | 675 |
| Zero-price rows after realignment | 3,842 |
| Realigned rows | 431,954 |
| Uncatalogued items | 431,954 |
| Final Pandas Silver rows | 2,633,521 |
| Pandas quarantine rows | 0 |
| Existing Pandas test suite | 22 passed |

Important finding: six-field records have the price in `category_code` and the user ID in `brand`; Silver applies a documented realignment rule. Do not mistake a deliberately synthetic test date (2019-12-31) for an observed source record. The known real placeholder is the 1970 timestamp above.

Working grain: one row represents one purchased product line/event within an order. This is provisional because the source has no quantity column and the meaning of the 675 exact repeated rows is not known.

---

## 5. Existing implementation and current status

### A. Foundations and profiling — COMPLETE

- GitHub repository and project structure.
- Windows Python environment and VS Code.
- Data source downloaded and documented.
- Full electronics profiling and findings recorded.
- Manifest, SHA-256 checksum and Parquet experiments.
- Source fields and row-level anomalies understood.

### B. Pandas Bronze — COMPLETE / VERIFIED

Existing module and scripts include:
- `src/commercelake/bronze.py`
- `src/commercelake/ingest.py`
- Bronze runner and checker scripts.
- Batch reading, raw-text preservation, row numbers, `_field_count`, file checksum, batch ID and lineage.
- Parquet output in parts.
- Hash-based output folder, write-then-rename and replay/skip protection.

Verified Pandas Bronze result:
- 11 part files.
- 2,633,521 rows.
- Distinct source row numbers 1 through 2,633,521.
- Field counts `{8: 2,201,567, 6: 431,954}`.
- One batch ID and one file fingerprint.

### C. Pandas Silver — COMPLETE / VERIFIED

Existing modules:
- `src/commercelake/silver.py`
- `src/commercelake/silver_job.py`

Implemented:
- Empty strings to null.
- Six-field row realignment.
- Timestamp parsing and placeholder flag.
- Typed price field.
- Zero-price and uncatalogued flags.
- Whole-dataset exact-repeat flag.
- Quarantine with reason.
- Lineage preservation.
- Summary JSON, output parts, replay guard and row accounting.

Verified result:
- 2,633,521 Silver rows.
- 0 quarantine rows.
- Flags match the answer key.
- 22 tests passed.
- Selected reconciliation checks passed.

Do not rewrite these Pandas modules or delete their outputs. They are the trusted baseline.

### D. WSL2 / Ubuntu / local Spark environment — COMPLETE

- Windows 11.
- WSL 2.
- Ubuntu 24.04 installed at `D:\WSL\Ubuntu-24.04`.
- VS Code connected via WSL extension.
- Project accessed at `/mnt/d/commercelake`, the same shared working folder as `D:\commercelake`.
- Linux venv: `.venv-linux`.
- Python 3.12.3.
- OpenJDK 17.0.21.1.
- Git 2.43.0.
- PySpark 4.1.3.
- pandas 3.1.1, pyarrow 26.0.1, pytest 9.2.0.

Local Spark toy job succeeded and returned a total of 1,600. The extended Spark smoke test also succeeded:
- Spark 4.1.3.
- Two zero-price sample rows.
- Four-row Parquet write/read.
- Raw CSV read returned 2,633,521 rows.

Normal Spark warnings about incubator modules, hostname resolution and native Hadoop library were observed. They did not block these tests.

### E. Linux parity checks — COMPLETE / VERIFIED IN USER-SHARED TRANSCRIPT

- Existing Pandas pytest suite: 22 passed on Linux.
- Existing Bronze check: 11 parts, 2,633,521 rows, correct field counts.
- Existing Silver checks: selected counts passed.
- Initial failures were due to Windows-style paths such as `data\bronze\...`; scripts were changed to forward slashes and checks then passed.
- `.gitattributes` created with `* text=auto eol=lf`.
- `.gitignore` includes `.venv-linux/`, Spark work folders and local data exclusions.
- `requirements.txt` includes `pyspark==4.1.3`.

### F. PySpark Bronze — BUILT AND VERIFIED

New files were created in the user's local project, including:
- `src/commercelake/spark_bronze.py`
- `scripts/run_bronze_spark.py`
- `scripts/check_bronze_spark.py`
- additional exploration scripts such as `scripts/spark_field_counts.py` and `scripts/spark_bronze_preview.py`.

Verified Spark behaviour:
- Spark raw field-count inspection: six-field rows 431,954; eight-field rows 2,201,567; quoted lines 0.
- Spark Bronze preview: 2,633,521 rows; source row number min 1, max 2,633,521, distinct count 2,633,521.
- Short rows retain raw values in Bronze and show null `price` and `user_id`.
- Spark Bronze Parquet output exists under `data/bronze_spark/electronics_purchases/sha256-...`.
- Spark Bronze checker compared Spark and Pandas data by `_source_row_number`.
- Matched rows: 2,633,521.
- Rows with any difference in source columns/field count/fingerprint: **0**.

Note: the visible `run_bronze_spark.py` execution printed `skipped` on both displayed runs because the target folder already existed. The independent Parquet comparison verified the existing Spark Bronze output. Do not describe those two visible invocations as a fresh `loaded` run.

### G. PySpark Silver — SUPERSEDED: completed in the prior chat (see update block); text below is the 25 Nov snapshot

New code was generated and run for:
- `src/commercelake/spark_silver.py`
- `scripts/spark_silver_repeats.py`

The Silver cleaning logic matched the Pandas answer key:
- Silver rows: 2,633,521.
- Quarantine rows: 0.
- Realigned: 431,954.
- Placeholder timestamps: 19,631.
- Zero-price flags: 3,842.
- Uncatalogued flags: 431,954.
- Exact repeats: 675.
- Price converted to `decimal(18,4)`.

Whole-dataset exact-repeat logic used a Spark window partitioned by the eight business columns and ordered by `_source_row_number`. The repeat script returned 675. Rows 1/2 were `false`/`true`; rows 3/4 were also `false`/`true`.

**Still pending and must not be marked complete yet:**
- `src/commercelake/spark_silver_job.py` was supplied in the transcript, but the job run output is not present.
- `scripts/run_silver_spark.py` was supplied, but its run output is not present.
- Full Spark Silver Parquet output and `_summary.json` are not yet verified.
- Independent full Spark Silver vs Pandas Silver row-by-row comparison is not yet evidenced.
- Spark Silver job tests/integration tests are not yet evidenced.
- Final Spark migration docs and Git commit/push after these scripts are not confirmed.

This is the **active next task**.

---

## 6. Current development environment and Git

Windows path: `D:\commercelake`  
Linux path: `/mnt/d/commercelake`

They are the same physical Git repository. There is one `.git` directory and one `main` branch; commit/push from either shell updates the same repo. Do not create separate clones unless there is a deliberate workflow reason.

Separate Python environments:
- Windows `.venv`
- Linux `.venv-linux`

Never commit either environment, local datasets, generated Parquet or Spark scratch data.

### Known commit history

- Earlier project commits include `5ced388`, `d69951d`, `b5fefac`, and `1a56abb`.
- From direct output in this chat: `4859ce2` — Configure Linux Spark development environment; pushed.
- From direct output in this chat: `12ce205` — Add initial PySpark smoke test; pushed.
- From the user-shared Claude transcript: `7636fd2` — Use forward-slash paths in scripts and ignore Linux Spark files; Claude transcript reports it was pushed.

The current Git log may contain more commits, but no fresh Git status/log was supplied after the later PySpark migration work. **Recheck before staging or committing.** Some newly created Spark files may still be untracked or uncommitted.

### Git rules

- Check `git status`, `git log --oneline -10`, and `git diff` before any broad staging.
- Never use `git restore .`, reset or delete generated data to solve a status problem without inspecting the exact paths and obtaining user approval.
- Do not use `git add .` blindly. Confirm data and virtual environments are ignored.
- Use the repo's `.gitattributes` policy and avoid undoing LF normalization.
- Do not run simultaneous Git operations from Windows and WSL on this shared worktree.
- After tests, stage specific intended files, inspect staged diff, commit and push.

---

## 7. (SUPERSEDED 28 Nov 2026) Exact next task — finish local PySpark Silver

Continue from the latest transcript state. Do not restart Spark Bronze.

### Step 1 — inspect current state

In Ubuntu:
```bash
cd /mnt/d/commercelake
source .venv-linux/bin/activate
git status
git log --oneline -10
```

Inspect whether these files exist:
- `src/commercelake/spark_silver.py`
- `src/commercelake/spark_silver_job.py`
- `scripts/spark_silver_repeats.py`
- `scripts/run_silver_spark.py`
- any Spark Silver tests/checkers.

### Step 2 — run the supplied Silver job

The intended job:
- Reads the existing Spark Bronze Parquet load.
- Applies `clean_bronze_spark`.
- Applies `add_exact_repeat_flag`.
- Checks `silver_rows + quarantine_rows == bronze_rows`.
- Writes Silver Parquet and quarantine only if non-empty.
- Writes `_summary.json`.
- Uses temporary output and rename.
- Skips when final target exists.

Run once, inspect output, then run a second time to validate skip/idempotency. If it reports skipped on the first visible run, investigate whether the target pre-existed; independently inspect and reconcile the output. Do not assume a skip proves a new build.

Expected full metrics:
- Bronze 2,633,521.
- Silver 2,633,521.
- Quarantine 0.
- Flags: realigned 431,954; placeholder 19,631; zero price 3,842; uncatalogued 431,954; exact repeats 675.

### Step 3 — independently reconcile Silver

Compare Spark Silver and Pandas Silver by stable `_source_row_number`, with null-safe equality. Compare all business columns, flags and required lineage. Investigate any mismatch; do not force numbers to match. Also inspect the summary JSON and Parquet metadata/row count.

### Step 4 — add tests

Create Spark Silver tests using tiny temporary fixtures, not the full dataset, for:
- six-field realignment;
- empty-string handling;
- timestamp placeholder flag;
- zero-price flag;
- quarantine reason;
- duplicate semantics, including rows split across partitions;
- row accounting;
- job write/read and replay/skip behaviour.

Use a shared Spark session fixture where sensible to reduce session startup time. Run all existing tests and new tests.

### Step 5 — finish and hand over

- Update docs with actual Spark implementation and actual test/reconciliation results.
- Check no data, Parquet outputs, `.venv`, `.venv-linux`, secrets or Spark work folders are staged.
- Commit and push verified code.
- Produce an exact handover and show a prominent **PYSPARK BRONZE & SILVER CHAT COMPLETE** notice only when every acceptance criterion is satisfied.

After this milestone, the next project phase is AWS foundations and S3, then AWS Glue/Iceberg. Do not start cloud resource provisioning before explaining expected charges and receiving explicit approval.

---

## 8. AWS implementation roadmap

After local PySpark Bronze/Silver are completely validated:

1. **AWS foundation and cost controls:** account readiness, MFA/root-user security, billing alerts/Budgets, region and service availability, IAM least privilege, AWS CLI profiles. No resource creation without approval.
2. **Amazon S3:** raw landing and lake prefixes, encryption, lifecycle/retention, access boundaries and source/month/batch layout.
3. **AWS Glue 6.0 + Iceberg v2:** managed Spark jobs, Glue Data Catalog, Bronze/Silver Iceberg tables, schema evolution, snapshots, compaction/maintenance, replay and incremental writes. Test local-to-managed compatibility.
4. **Primary 285M event source:** start with one monthly file/partition after disk, runtime and cost checks; maintain source isolation and measured data quality.
5. **Gold + Athena + dbt-athena:** source-aware dimensions/facts, session metrics, marts, tests and reconciliation.
6. **Airflow + Docker:** local Airflow DAG orchestrating Glue jobs and dbt; optional MWAA only after cost review.
7. **Governance and operations:** Lake Formation, IAM, CloudWatch, runbooks and failure-recovery demonstrations.
8. **RAG Copilot:** curated corpus, Bedrock Knowledge Bases, S3 Vectors, embeddings, approved Athena SQL, citations, abstention and evaluation.
9. **Streamlit + CI/CD + portfolio release:** usable UI, GitHub Actions, architecture/ERD, metrics, runbooks, setup/cost guide and demo.

Keep the plan sequential and local-first. Do not download/process all 285M events at once without measuring file sizes, local disk capacity and cloud cost.

---

## 9. User's AWS and cost constraints

- Explain every planned AWS resource and why it is needed.
- Estimate cost using current AWS pricing sources for the selected region and expected usage; state assumptions and uncertainty.
- Set budget alerts before provisioned work.
- Ask for explicit permission before creating any paid or billable cloud resource.
- Prefer serverless/short-lived execution, small representative test partitions and cleanup after runs.
- Stop or delete development resources when no longer needed.
- Avoid claiming a cloud deployment exists until a real run has been executed and verified.

---

## 10. Documents and project knowledge

Keep the existing learning PDFs and notes as historical learning records:
- Beginner foundations.
- Profiling.
- Bronze foundations.
- Silver layer.
- After-Silver WSL/PySpark setup.

They remain useful for understanding completed work, but any old Azure/Databricks blueprint is superseded by `CommerceLake_Project_Blueprint_v3_AWS.md`.

Use these current control documents:
- `PROJECT_CONTEXT_AWS.md` — current-state handover and exact next task.
- `CommerceLake_Project_Blueprint_v3_AWS.md` — approved target architecture and implementation plan.
- `CommerceLake_Progress_Tracker.md` — milestone statuses and acceptance criteria.

If the repository's existing filenames are still `PROJECT_CONTEXT.md` and `CommerceLake_Project_Blueprint_v2.md`, decide with the user whether to replace/rename them. Do not silently create conflicting old and new versions in Git.

---

## 11. Source and platform references

### Data sources
- REES46 official datasets: https://rees46.com/en/datasets
- Multi-category events: https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store
- Electronics purchase history: https://www.kaggle.com/datasets/mkechinov/ecommerce-purchase-history-from-electronics-store

### AWS platform
- AWS Glue versions/runtime: https://docs.aws.amazon.com/glue/latest/dg/release-notes.html
- AWS Glue + Iceberg: https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-format-iceberg.html
- Lake Formation with Glue: https://docs.aws.amazon.com/glue/latest/dg/security-lf-enable.html
- AWS Lake Formation: https://docs.aws.amazon.com/lake-formation/latest/dg/
- Athena Iceberg: https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg.html
- Bedrock Knowledge Bases region/model support: https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-supported.html
- S3 Vectors regions: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-regions-quotas.html
- dbt AWS Iceberg support: https://docs.getdbt.com/docs/build/iceberg/adapters/aws-iceberg-support
- dbt-athena: https://dbt-athena.github.io/
- Apache Airflow: https://airflow.apache.org/docs/

**Final principle:** CommerceLake is one continuous project. Maintain source-data integrity, distinguish observed from synthetic data, verify every implementation with real outputs, be transparent about AI assistance, and build one reliable milestone at a time.
