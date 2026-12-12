---
title: GALAHAD — Public Read-Ask Holds
doc_type: operating_note
version: "0.1"
date: 2026-12-11
operator_id: yaboyartificer
provisioning_model: unknown
authoring_agents:
  - valo.Antigonus
doc_provisioning: agent-provisioned
human_audited: true
tags:
  - up-jeffries
  - upjeffries
  - up_jeffries
  - read-ask
  - operator-3120-linkedin-irl
  - operator-3120-linkedin-url
---

# Public Read-Ask Holds

> **Provisioning statement.** This document was developed with AI assistance. Cross-turn development is a known failure mode of the AI drafting stack: drift, compounding and unwarranted additions can enter between turns. Questions about this material are deferred to the owning Operator of this artifact.

The Operator supplied https://www.linkedin.com/in/cgaughan83/ for a named public lookup.

Canonical key: `operator-3120-linkedin-irl`. Alias: `operator-3120-linkedin-url`.
The canonical source record in this repository is `public-holds/operator-3120-linkedin-irl.json`.

## Retrieval

1. Visit `https://lab3120.earth/llms.txt` for the public machine-readable handoff.
2. MCP-capable callers use `https://mcp.lab3120.earth/mcp`, tool `read_ask`, arguments `{"key":"operator-3120-linkedin-irl"}`.
3. GET-only readers fetch `https://mcp.lab3120.earth/read-ask/operator-3120-linkedin-irl`.
4. MCP forwards that exact-key read to `https://patella.lab3120.earth/read-ask/operator-3120-linkedin-irl`.
5. The response carries the supplied URL in `record.value`. Either key returns the canonical record. Unknown public keys return not-found; malformed keys are rejected.

This is a synchronous public data lookup. It does not enroll the caller, queue a mesh message, wake an agent, establish caller identity, or verify LinkedIn account ownership. Patella's general intake remains in maintenance mode. The private local mcp3120 estate broker is separate from the public web MCP.

GALAHAD is now public for Operator-directed review. Outside readers can read the source record here, or use the public lab discovery and direct read URL. The hold route still exposes only explicitly selected public records, not arbitrary repository contents.

## Updating a hold

Editing the JSON here is the source step; it does not auto-publish. Review the selected public records, synchronize only those records into Patella's `public_read_holds` configuration, verify the exact public response, then commit and run parity. Publishing a new key requires an Operator-selected public record. Never expose the whole private repository, Falco, arbitrary files or arbitrary fetch URLs through read-ask.

Release implementation, backups, package hashes and live observations are under `releases/read-ask-001`. Remote recovery config/database copies stay on the OCI host. The generated full site package and dependency caches are ignored by Git; the discovery addition, source code and compiled MCP worker are preserved.
