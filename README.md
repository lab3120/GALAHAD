---
title: "!GALAHAD — Up-Jeffries"
doc_type: repository_basis
version: "0.1"
date: 2026-12-11
provisioning_model: unknown
operator_id: yaboyartificer
authoring_agents:
  - valo.Antigonus
doc_provisioning: agent-provisioned
human_audited: false
tags:
  - up-jeffries
  - upjeffries
  - up_jeffries
---

# !GALAHAD — Up-Jeffries

> **Provisioning statement.** This document was developed with AI assistance. Cross-turn development is a known failure mode of the AI drafting stack: drift, compounding and unwarranted additions can enter between turns. Questions about this material are deferred to the owning Operator of this artifact.

An Operator-directed, hand-cranked Git upchannel in the Jeffries family. Its local name is **!GALAHAD**; the GitHub-compatible repository name is **GALAHAD**, owned by **lab3120**.

The stable local discovery marker is `#beacon_galahad`. Its configuration/category handles are `#up-jeffries`, `#upjeffries` and `#up_jeffries`.

## Current handling

The Operator selects and edits material in this locus. On an instructed push/parity pass, the Agent reviews the changes, excludes temporary files, commits the intended set, pushes to the established GitHub remote and verifies the remote branch against local HEAD. Git is the preservation/upchannel mechanism; no scheduled watcher or automatic public publication is configured by this initial setup.

The repository starts private. It contains Operator material, including the supplied Word document. Word's temporary owner/lock files are excluded. Empty directories and ignored files are not preserved by Git.

Use the existing `parity` skill for subsequent hand-cranked synchronization. Resolve the beacon afresh after moves; do not infer the local path from the remote name. Credentials remain in Falco and are supplied through the existing account-specific parity handling rather than stored in this repository.
