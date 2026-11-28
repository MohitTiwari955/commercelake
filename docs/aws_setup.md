# AWS setup record — CommerceLake

**Last updated:** 28 November 2026
**Labels:** *Verified* = command output or screenshot was seen. *User-reported* = the user said it was done, no output seen.
**Privacy:** this file is committed to Git. It deliberately contains no account ID, no access keys and no real bucket name. Keep the real bucket name in a local, git-ignored `.env`.

## 1. Account

| Item | Value | Status |
|---|---|---|
| Account name | `commercelake-dev` | Verified |
| Sign-up path | Advanced (traditional) sign-up | Decision |
| Why | Needed to choose `ap-south-1` and keep full IAM / Lake Formation control. The new project-based sign-up would pin an India account to Sydney (`ap-southeast-2`). | Decision |
| Plan | Free plan | Verified (Billing console) |
| Credits | $120.00 remaining on 28 Nov 2026 | Verified |
| Plan time left | 181 days on 28 Nov 2026 (ends about 28 May 2027) | Verified |

**Hard rules**
- Never click **Upgrade plan** without a deliberate decision. Upgrading to Paid cannot be undone.
- Never enable **IAM Identity Center** or create an **AWS Organization**. On a Free plan this auto-upgrades the account to Paid and expires the credits.
- Before the plan ends (about 28 May 2027), capture screenshots, docs and any data worth keeping. After expiry there is a 90-day window to upgrade, otherwise the account is lost.

## 2. Identities and access

| Identity | Purpose | Status |
|---|---|---|
| Root user | Emergencies and account recovery only. MFA enabled. | User-reported |
| IAM user `commercelake-admin` | All daily work. Console sign-in plus MFA. **No access keys.** | Verified (CLI identity), MFA user-reported |
| Permissions on `commercelake-admin` | `AdministratorAccess` (temporary) | Decision: narrow in the Glue/S3 phase |
| IAM access to Billing pages | Activated | User-reported |

## 3. Region

Target region: **`ap-south-1` (Mumbai)**. The bucket location was verified as `ap-south-1`.
Not yet verified for this Free plan: availability of Glue, Lake Formation, Athena, Bedrock Knowledge Bases and S3 Vectors in Mumbai.

## 4. Cost controls

| Budget | Setting | Status |
|---|---|---|
| `My Monthly Cost Budget` | $100/month. Email alerts: actual > 85%, forecast > 100%, actual > 100%. Recipient address verified. | Verified |
| `commercelake-early-warning` | $10/month. Alerts: actual 50%, actual 80%, forecast 100%. Credits not subtracted. No actions (notification-only budgets are free). | User-reported (settings not read back) |

Budgets only warn; they do not stop spending. Budget data refreshes a few times a day, so alerts can lag.

## 5. AWS CLI

- AWS CLI v2.42.5 installed in Ubuntu 24.04 (WSL).
- Profile `commercelake`, signed in with `aws login --remote --profile commercelake` using the IAM user's console credentials (short-lived session, no stored keys).
- Verified identity: `user/commercelake-admin`.
- If a command reports an expired or missing session, run the `aws login` command again.
- Session shortcut: `export AWS_PROFILE=commercelake`.

## 6. Amazon S3

Bucket: `commercelake-dev-<8 random characters>` in `ap-south-1`.

| Setting | Value | Status |
|---|---|---|
| Region | `ap-south-1` | Verified |
| Block Public Access | All four settings on | Verified |
| Default encryption | SSE-S3 (`AES256`) | Verified |
| Versioning | Off | Chosen at creation |
| ACLs | Disabled | Chosen at creation |

Planned layout (prefixes appear only when files are uploaded):

```text
raw/<source_system>/event_month=YYYY-MM/batch_id=<id>/
lake/bronze|silver|gold/...
quarantine/<source_system>/...
documents/...
raw/_sandbox/        <- test files only, deleted at cleanup
```

**Round-trip test (28 Nov 2026, verified)**
- Sample: first 5,000 data rows of `kz.csv` plus the header, 686,936 bytes. Includes six-field rows.
- Uploaded to `raw/_sandbox/kz_sample_5000.csv`, downloaded back, compared with `sha256sum`.
- Both SHA-256 values: `56300cfaf54fa73d75548f01774228594509666a88d3acfa31a138a94ac29837`. They match.
- `git status --short` was empty, so no data files are staged.

## 7. Expected costs

- Creating a bucket is free. Charges are for storage, requests and data leaving AWS.
- S3 Standard in Mumbai was listed at about $0.025 per GB-month on a third-party page dated February 2024. Confirm on the official AWS pricing page before relying on it.
- Data transfer out to the internet is free for the first 100 GB per month.
- The test sample (under 1 MB) costs a fraction of a cent per month. The whole `kz.csv` (about 298 MB) would be roughly one cent per month.
- Credits pay on the Free plan. Glue, Athena and Bedrock use credits much faster than S3, so keep runs small.

## 8. Teardown

Run these only when you intend to delete the data. Check what is there first.

```bash
export AWS_PROFILE=commercelake
BUCKET="<real-bucket-name>"
aws s3 ls s3://$BUCKET --recursive               # read-only: look before deleting
aws s3 rm s3://$BUCKET/raw/_sandbox/ --recursive # removes only the test files
# Full removal (deletes EVERYTHING in the bucket, then the bucket):
aws s3 rm s3://$BUCKET --recursive
aws s3api delete-bucket --bucket "$BUCKET" --region ap-south-1
```

Versioning is off, so `rm --recursive` removes all objects. If versioning is ever turned on, old versions must be deleted too.

## 8a. Known gaps

- Root and IAM-user MFA, billing-access activation and the $10 budget are user-reported, not seen.
- No least-privilege policies yet; `commercelake-admin` is an administrator.
- The scripted (boto3) upload with a manifest is not built yet. Only the manual round trip is done.
- Service availability for the rest of the stack in Mumbai on this plan is unverified.
