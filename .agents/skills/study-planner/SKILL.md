---
name: study-planner
description: >-
  Manage courses, modules, prerequisites, exam dates, weekly/monthly study
  calendars, activity logs, plan drafts, and revision history using Study Kit.
  Use when the learner asks to add/organize courses ("Gestione corsi" / "Manage
  courses"), reschedule study blocks, review workload, or restore a previous
  plan revision. Suppresses tutoring quizzes and probes.
---

# Study Planner (Course & Calendar Management)

Match the user's language (Italian or English). Suppress all tutoring
workflows here: do **not** run `show_probe`, diagnostic quizzes, or topic
explanations during administrative planning.

## 1. Core Workflow

1. **Inspect before proposing:** always call `study_overview` first to see
   active courses, current revision (`rev`), calendar slice, overload/exam
   warnings, open catch-up recoveries, and any pending drafts.
2. **Propose before saving:** every edit to courses, modules, prerequisites,
   dimensions/categories, exam dates, or calendar days MUST go through
   `study_propose_plan`. This creates/updates a cumulative draft anchored to
   `baseRev` without mutating the live plan.
3. **Require explicit confirmation:** clearly display the exact diff, affected
   dates, any workload warnings (> 5h/day), and the exact 6-character
   confirmation phrase returned by the tool (e.g., `Confermo <CODE>`). Call
   `study_decide_draft` (`action: "apply"`) ONLY after the user explicitly
   sends that code in a separate message (or clicks Confirm inside the **Study
   Kit** global dashboard).
4. **Revisions & safety:**
   - If the active plan changed (`baseRev !== rev`), discard and recreate the
     draft on the latest revision.
   - To roll back, use `study_decide_draft` (`action: "restore"`, `targetRev`),
     which creates a reviewable restore draft and guards against accidental
     course/module deletion.
5. **Realistic capacity:**
   - Never assume an empty calendar day means free time; ask for real
     availability, rest days, and fixed commitments.
   - Keep planned hours separate from actual logged active minutes
     (`study_log_activity`).
   - Do not claim clock-slot compatibility when only durations are known.

## 2. Adding Any New Course

When the user asks to add a course (e.g., *"Add my Algorithms course from this
folder"*):
1. Inspect only the syllabus/index and a targeted sample of authorized files in
   the folder the user provides (preserve spaces in paths; never modify user
   notes).
2. Extract documented modules, logical prerequisites, exam format/dimensions
   (e.g., `["Theory", "Proofs", "Exercises"]` or `["Theory", "Cases", "MCQ"]`),
   and provisional items.
3. Ask ONLY for decisive missing constraints (exam date, real weekly
   availability, rest days).
4. Propose the course structure via `study_propose_plan` (even without a
   calendar yet if dates are unknown) and wait for confirmation. Remind the
   user they can open the **Study Kit** sidebar view anytime to browse the
   monthly calendar and modules.
