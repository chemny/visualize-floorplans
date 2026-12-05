# Release review · 0.2.14 · 2026-12-05

First public release since 0.2.2. Skill version 0.2.14; workbench build 0.2.9.

Checked:
- GitHub CI on macOS and Windows with Python 3.11 and 3.13: Python regression, JavaScript module regression, engine provenance and component capability index.
- macOS only, run locally: generated-workbench browser acceptance and cross-layout matrix on the bundled reference and synthetic layouts, three Blender 5.2 API checks, synthetic narration/four-stage browser integration.
- macOS only, one private case: route planning through the complete camera rehearsal reproduced the previously reviewed frames exactly. The rehearsal still reports screen findings; that case has no accepted final video, and the case is not part of this release.

Not checked:
- Recognition and layout from a new floor-plan image, end to end.
- Video capture and narration on a real case for this version.
- Windows browser, Blender and full Agent workflow; live runs in other Agent clients.
- Image and video providers. Checks do not certify construction fidelity or viewing comfort.

Known limit: where a wall can only be shown by a very wide sweep, it may conflict with furniture readability, observation time or doorway turn limits; the user decides whether the case gets an exception.

# Release review · 0.2.2 · 2026-10-08

Homeowner tour methods and a second accepted example are included. Current local checks are recorded under the ignored release preparation directory. Codex/macOS is exercised; Windows remains source-reviewed, and Claude Code/OpenClaw remain untested. Existing disclosed compatibility boundaries are unchanged. The accepted example retains pending internal continuous playback inspection separately from explicit user acceptance.

# Release review · 0.2.1 · 2026-10-07

Current Skill and shared H5 engine identity: **0.2.1**. Codex/macOS executes the
Python and Node regression suite. Windows receives static path, UTF-8, subprocess
and browser-file review, not Windows runtime certification. Claude Code and
OpenClaw discovery and host image integrations remain untested. The owner
explicitly accepted publishing with these boundaries disclosed. Historical
reports below retain their original scope and do not certify newer behavior.

The release includes reusable workflow, furniture rules, editing, local project
save/confirmation and portable exports. A different-floorplan test was completed
locally as a concept workflow, but its private source and media are excluded from
this public release. The previously authorized bundled reference is preserved.

# Beta release validation · 0.2.0-beta.3

Checked on 2026-10-06. This is a bounded same-case and packaging report, not a
cross-floorplan certification. At that historical checkpoint, private plans and media were excluded. The current release includes the provider-authorized curated reference case, documented in `assets/reference-cases/jujian-champagne-pearl/README.md`.

## Executed checks

- 155 Python regressions, including invalid/stale review, source binding,
  route clearance, cue timing and Chinese JSON/path handling.
- Eight focused Node subject-window checks: duration, flicker, tiny subjects,
  close walls, stale revision, missing objects, sampling and all-object coverage.
- Source compilation reproduces the bundled H5 engine byte for byte using the
  existing maintenance dependencies; normal users need no esbuild installation.
- Clean-directory source installation: read-only environment discovery,
  regression suite, subject tests and actual same-case standalone H5 build.
- Same-case actual model: eleven observation chapters, two Hz sampling, each
  declared subject readable for at least two continuous seconds, no relaxed
  visibility policy. Actual mesh clearance, fixture emission and luminous-face
  visibility gates pass. The radius remains a camera-envelope approximation,
  not certified human passage or a construction requirement.
- A case-local source record has current original/drawing hashes, independent
  scan-axis anchors and explicit derived versus designed geometry provenance.
- Two public-space AI outputs were compared with their exact actual H5 cameras;
  original generated/reference hashes verified a legacy metadata migration.
  Other generated views are not certified by that two-image review.
- Newly generated case outputs retain pending human acceptance. Passing numeric
  checks cannot publish an accepted-delivery label; unchanged approved case
  artifacts remain preserved separately.

## Static portability review

Reviewed production Python path handling, UTF-8 JSON reads/writes, argument-list
subprocess calls, executable/module discovery, Node file URLs and HTTP serving,
and Windows font discovery. Chinese and space-containing paths were exercised
on macOS with default-encoding warnings treated as errors. No installation uses
private directories or copied browser profiles. The optional macOS Blender
application fallback is guarded by the OS check; explicit executables also work.

Windows was not executed on a Windows host. Playwright/Chromium, FFmpeg and fonts
must already be available or installed through a separately authorized flow.
Codex/macOS was exercised; Claude Code and OpenClaw host discovery and image-tool
integration were not executed. Static review is not runtime certification.

## Deferred and pending

A different-floorplan end-to-end run and Seedance generation are deferred.
Fresh case geometry/visual/user acceptance stays case-local and pending until
reviewed. There is no fully automatic upload recognition, AI visual adjudication,
construction-grade claim or implicit approval in this release.
