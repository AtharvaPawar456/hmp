# CLAUDE.md

Instructions for Claude Code (and other AI coding agents) working in this repository.

## Excluded files

- `/cp.txt` (repo root) — always exclude this file from any review purpose (reviews, analysis, context-gathering). Never read, quote, or summarize its contents as part of a task. This also applies to `cp.txt` in the source Django codebase (`mydjtest`).

## Workflow for tasks

1. Before starting a task, write a plan to `aispace/task-<num>.md` (next sequential number — see `aispace/task-index.md`) with a checkbox per step.
2. Keep `aispace/task-index.md` up to date with one line per task (number, title, status, file location).
3. If a step needs the user's clarification or involves a critical decision, call it out in the step and get confirmation before proceeding — do not make critical decisions unilaterally.
4. Get the user's review and approval of the plan before executing it.
5. Execute the approved plan one step at a time, marking each checkbox done (`[x]`) as that step completes.
6. When a task is complete, move its task file into `aispace/archive-task/` and update `aispace/task-index.md` accordingly.

## About this repo

A lightweight static clone of the HandMade Projects (HMP) site, hosted on GitHub Pages while the Render.com hosting of the Django app (`mydjtest` repo) is suspended. Entry point: `index.html`. Plain HTML + Tailwind CSS via CDN; keep it light.
