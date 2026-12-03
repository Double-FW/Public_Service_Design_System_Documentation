# Sync the Public Service Design System to Hugging Face

GitHub is the authoring source. The weekly one-way sync exports reviewed Markdown and three guidance registers from the public GitHub repository to the existing Hugging Face dataset. The first export replaces the empty MIT starter dataset card. Later runs maintain the generated files. The publisher leaves other destination files and the dataset visibility intact.

- [GitHub source](https://github.com/Double-FW/Public_Service_Design_System_Documentation)
- [Hugging Face destination](https://huggingface.co/datasets/GarethFW/Public_Service_Design_System)

## 1. Merge the sync files into GitHub

Open the [sync pull request search](https://github.com/Double-FW/Public_Service_Design_System_Documentation/pulls?q=is%3Apr+head%3Ahuggingface-public-service-design-system). Select **Prepare the Public Service Design System Hugging Face sync**. Review **Files changed**, then select **Merge pull request** and **Confirm merge**.

| File on GitHub | Purpose |
|---|---|
| [huggingface/export-config.json](export-config.json) | Names the exact destination and lists the Markdown paths approved for export. |
| [huggingface/requirements.txt](requirements.txt) | Declares the Python dependency for publishing. |
| [huggingface/WORKFLOW_TO_COPY.txt](WORKFLOW_TO_COPY.txt) | Contains the workflow to copy in step 5. |
| [huggingface/SETUP.md](SETUP.md) | Contains this setup. |
| [scripts/sync_huggingface.py](../scripts/sync_huggingface.py) | Builds, checks and publishes the dataset. |
| [tests/test_sync_huggingface.py](../tests/test_sync_huggingface.py) | Checks the export and publishing safeguards. |

**Expected outcome:** All six files are on [GitHub main](https://github.com/Double-FW/Public_Service_Design_System_Documentation/tree/main). No manual folder uploads are needed when using the pull request.

## 2. Create a dataset-scoped Hugging Face token

1. Sign into Hugging Face as `GarethFW` and open [Access Tokens](https://huggingface.co/settings/tokens).
2. Select **Create new token**, choose **Fine-grained** and name the token `psds-github-sync`.
3. In the **Repositories** permissions, select the specific dataset `GarethFW/Public_Service_Design_System` and allow **Read access to contents of selected repos** and **Write access to contents/settings of selected repos** for that dataset.
4. Create the token and copy the value starting with `hf_`. Paste it directly into the GitHub secret in step 3.

**Expected outcome:** The token grants read and write access to this dataset so the publisher can compare the current files and write any updates. [Hugging Face token guidance](https://huggingface.co/docs/hub/en/security-tokens)

## 3. Add the GitHub secret

1. Open [GitHub Actions secrets](https://github.com/Double-FW/Public_Service_Design_System_Documentation/settings/secrets/actions).
2. Select **New repository secret**.
3. Enter `HF_TOKEN` in **Name**. In **Secret**, paste the complete `hf_` value. Select **Add secret**.

**Expected outcome:** Under **Repository secrets**, GitHub lists `HF_TOKEN` and hides its value. [GitHub secret guidance](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets?tool=webui)

## 4. Add the GitHub variable

1. Open [GitHub Actions variables](https://github.com/Double-FW/Public_Service_Design_System_Documentation/settings/variables/actions).
2. Select **New repository variable**.
3. Enter `HF_DATASET_ID` in **Name** and `GarethFW/Public_Service_Design_System` in **Value**. Select **Add variable**.

**Expected outcome:** `HF_DATASET_ID` shows the dataset ID exactly as above, with no URL prefix or trailing slash. The exporter checks it against the fixed destination.

## 5. Install the workflow on main

1. Open the [raw workflow template](https://raw.githubusercontent.com/Double-FW/Public_Service_Design_System_Documentation/main/huggingface/WORKFLOW_TO_COPY.txt) and copy the entire file.
2. Open [Create a file on GitHub main](https://github.com/Double-FW/Public_Service_Design_System_Documentation/new/main). In **Name your file**, enter `.github/workflows/huggingface-sync.yml`, including the initial dot and both slashes.
3. Paste the template into the editor. Select **Commit changes**, use `Enable weekly Hugging Face dataset sync` for the commit message and confirm. If GitHub offers only a new branch, choose that option, open the pull request and merge it into `main`.

**Expected outcome:** [huggingface-sync.yml](https://github.com/Double-FW/Public_Service_Design_System_Documentation/blob/main/.github/workflows/huggingface-sync.yml) exists on `main`. The **Sync Public Service Design System dataset** workflow appears in [GitHub Actions](https://github.com/Double-FW/Public_Service_Design_System_Documentation/actions).

## 6. Run the first sync from main

1. Open [Sync Public Service Design System dataset](https://github.com/Double-FW/Public_Service_Design_System_Documentation/actions/workflows/huggingface-sync.yml).
2. Select **Run workflow**, choose branch **main**, then select the green **Run workflow** button in the menu. Refresh once the run appears.
3. Open the new run and select the **publish** job. Check **Test export and publishing safeguards**, **Build and validate dataset files** and **Publish to the existing dataset**.

**Expected outcome:** The run is green. The build log shows the GitHub source SHA, document count and section count. The audited source produced 102 documents and 1,456 section records. Counts can change after guidance edits. For the current starter dataset, the publish log should say `Updated 10 managed files in one Hugging Face commit`. [GitHub manual run guidance](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow?tool=webui)

## 7. Verify Hugging Face and the weekly schedule

1. Open [Files and versions](https://huggingface.co/datasets/GarethFW/Public_Service_Design_System/tree/main). Check the files below and confirm the source SHA in `provenance.json` matches the build log.
2. Open the [dataset card](https://huggingface.co/datasets/GarethFW/Public_Service_Design_System). Check that the viewer offers `knowledge_chunks` and `documents`. Viewer processing can take time after an upload.
3. Optionally run the workflow again on the same `main` revision. A green run with `No changes; the dataset is already up to date.` confirms the destination matches and creates no new Hugging Face commit.
4. The recurring workflow is scheduled for **Mondays at 07:23 UTC** (07:23 GMT or 08:23 BST). After the first Monday, open the [workflow history](https://github.com/Double-FW/Public_Service_Design_System_Documentation/actions/workflows/huggingface-sync.yml) and check for a green run labelled **Scheduled**. GitHub can start a scheduled run after the configured time.

| Files expected on Hugging Face | What they contain |
|---|---|
| `README.md`, `LICENSE` | Generated dataset card and the GitHub MIT licence |
| `documents.jsonl`, `knowledge_chunks.jsonl` | Full Markdown documents and section records with stable document IDs and source links |
| `provenance.json`, `record_schema.json`, `export_manifest.json` | Source SHA, record fields and file checksums |
| `guidance/identifier-register.json`, `guidance/test-requirements.json`, `guidance/principles/governance-map.json` | Original GitHub registers and governance map |
| `.gitattributes` | Existing Hugging Face file |

**Expected outcome:** The dataset revision links to the exact GitHub revision that produced it. The manual run demonstrates publishing and the first green scheduled run confirms the recurring trigger. [GitHub scheduling guidance](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

## If the first run fails

| Where the run stops | What to check |
|---|---|
| Workflow absent or **Run workflow** unavailable | The file is on `main` at the exact path in step 5, Actions is enabled and your GitHub account has write access. |
| Build reports a fixed destination mismatch | The repository variable from step 4 matches `GarethFW/Public_Service_Design_System` exactly. |
| Build reports a mismatch with the identifier register | Review the change to the guidance register and the approved paths in `huggingface/export-config.json` together. |
| Publish reports a missing token, HTTP 401 or 403 | Check that the GitHub repository secret is named `HF_TOKEN` and that the Hugging Face token still grants write access to the correct dataset. |
| Publish reports existing managed files or foreign provenance | Review the destination's file history and provenance before attempting to publish again. |
| The Hugging Face destination changed during upload | Check its latest commit, then run the workflow again against that revision of the destination. |

After correcting a setting, start a fresh manual run from `main`.
