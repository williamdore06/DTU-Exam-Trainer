"""Build update.json for a GitHub release of DTU Exam Trainer (run by .github/workflows/update-manifest.yml).

    python make_update_json.py <folder with the release's zips> <tag> <repo "owner/name"> [notes file]

The zips are found by name (anything containing "Windows"/"Mac" and ending in .zip). The version is read
from program/trainer.py inside the zips and must match the tag (v2.7 -> 2.7); otherwise the script fails,
because a manifest that announces a version the zip does not contain would make every copy update forever.
"""
import datetime, hashlib, json, re, sys, zipfile
from pathlib import Path

APP_ID = "dtu-exam-trainer"


def version_in(zip_path: Path) -> str:
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if n.endswith("program/trainer.py")]
        if not names:
            sys.exit(f"{zip_path.name}: program/trainer.py not found – is this a DTU Exam Trainer zip?")
        m = re.search(r'^VERSION = "([^"]+)"', z.read(names[0]).decode("utf-8"), re.M)
        if not m:
            sys.exit(f"{zip_path.name}: no VERSION in trainer.py")
        return m.group(1)


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    folder, tag, repo = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    notes = Path(sys.argv[4]).read_text(encoding="utf-8").strip() if len(sys.argv) > 4 and Path(sys.argv[4]).is_file() else ""
    tag_version = tag.lstrip("vV").replace(",", ".")
    zips = {}
    for p in sorted(folder.glob("*.zip")):
        n = p.name.lower()
        if "windows" in n: zips["windows"] = p
        elif "mac" in n: zips["mac"] = p
    if not zips:
        sys.exit("no Windows or Mac zip attached to the release")
    downloads = {}
    for plat, p in zips.items():
        v = version_in(p)
        if v.replace(",", ".") != tag_version:
            sys.exit(f"{p.name} contains version {v}, but the release tag is {tag} – rebuild the zip or fix the tag")
        data = p.read_bytes()
        downloads[plat] = {"url": f"https://github.com/{repo}/releases/download/{tag}/{p.name}",
                           "sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}
    # first paragraph of the release text as the short note shown in the app (the full text is on the release page)
    paras = [x.strip() for x in notes.replace("\r", "").split("\n\n") if x.strip() and not x.strip().startswith("#")]
    short = re.sub(r"[*_`>]", "", paras[0] if paras else "").replace("\n", " ").strip()
    if len(short) > 240:
        short = short[:237].rsplit(" ", 1)[0] + "…"
    manifest = {"app": APP_ID, "latest": tag_version, "released": datetime.date.today().isoformat(),
                "notes": {"en": short, "da": short}, "page": f"https://github.com/{repo}/releases/tag/{tag}",
                "min_version": "2.7", "downloads": downloads}
    out = folder / "update.json"
    out.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"update.json for {tag_version}: " + ", ".join(f"{k} {Path(v['url']).name}" for k, v in downloads.items()))


if __name__ == "__main__":
    main()
