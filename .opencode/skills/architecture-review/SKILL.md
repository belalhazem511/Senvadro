---
name: architecture-review
description: Review module boundaries and decisions for maintainability, testability, secure contracts and justified complexity.
---

# Architecture Review

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Read architecture, module boundaries, relevant TDRs and task scope. Mark decisions accepted, proposed or superseded. Identify quality drivers: conversion, speed, brand animation, maintainability and data/privacy.
2. Map imports and data flow across app, features, design-system, experience, infrastructure and shared. Prevent presentation depending on private infrastructure, quotation domain depending on React/3D, and shared modules importing feature internals. Check for cycles and duplicate contracts.
3. Validate client/server trust boundaries and rendering: secrets and authoritative pricing server-side; semantic content independent of hydration/canvas; feature logic isolated from scene state. Inspect provider failure handling and state ownership.
4. Challenge new abstractions, microservices, databases, dependencies and global state against actual requirement. Compare simpler alternatives with trade-offs; require TDR for changed boundaries, framework, persistence or provider.
5. Review ability to test each slice independently, integrate via stable contracts, deploy/rollback and monitor failures. Ensure shared ownership changes are sequenced before parallel builder work.
6. Report evidence using paths/imports, expected contract, actual behavior and risk. Propose changes rather than implementing in review mode.

## Required output
Architecture assessment with boundary findings, trade-offs, decision changes and verification plan.

## Acceptance / stop conditions
No silent TDR override, dependency cycles or pricing/secret boundary breach; scope and rationale clear. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
