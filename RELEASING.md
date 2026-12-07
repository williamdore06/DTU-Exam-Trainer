# Publishing a new version

Copies of DTU Exam Trainer from version 2.7 on check this repository's **latest release** for a new version (at most once a day, when the program starts). Publishing an update is done entirely on github.com:

1. Raise the version (`VERSION` in `trainer.py`, plus the installer version numbers) and build the two zips.
2. On GitHub: **Releases → Draft a new release**.
3. **Choose a tag:** type the version with a `v` in front, e.g. `v2.8`, and pick *Create new tag on publish*. It must match the version inside the zips, or no update is announced.
4. Title, e.g. `DTU Exam Trainer 2.8`. The **first paragraph** of the description is shown in the app as the short "what's new" note; the rest is shown on the release page.
5. Drag in both zips (their names must contain `Windows` and `Mac`, e.g. `DTU-Exam-Trainer-Windows_v2.8.zip`).
6. Leave *Set as a pre-release* **unticked** (pre-releases are not offered) and click **Publish release**.

Within a minute the *Attach update.json to the release* workflow (tab **Actions**) adds `update.json` to the release. Once it has a green tick, every installed copy will offer the update the next time it starts.

**If the workflow fails** (red cross under *Actions*), open it: the usual reason is that the tag and the version inside the zips differ, or a zip is missing. Fix the release (edit it and replace the zip), then run the workflow again with *Run workflow* and the tag.

**Testing first:** publish as a *pre-release* – it is not offered to anyone, but the workflow still attaches `update.json`. To test in-app updating against it, start the app with the environment variable `DTU_EXAM_UPDATE_URL=https://github.com/williamdore06/DTU-Exam-Trainer/releases/download/v2.8/update.json`. When it works, edit the release, untick *pre-release* and save.

The zips no longer need to be committed to the repository – the release holds them, and `releases/latest` is a stable download link for the README.
