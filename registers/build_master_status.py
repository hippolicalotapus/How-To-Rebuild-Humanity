#!/usr/bin/env python3
"""Rebuild registers/MASTER-STATUS.md from manuscript/<VOL>/PLAN.md (task X17).

Run from the repo root: python3 registers/build_master_status.py
Counts come only from files in the repository: the Status column of each
PLAN.md chapter table, the chNN-*.md files present, and git commit times.
"""
import glob, os, re, subprocess, datetime

VOLS = {
 "A01": "Survival", "A02": "Agriculture", "A03": "Medicine", "A04": "Materials and tools",
 "A05": "Energy and mechanics", "A06": "Construction", "A07": "Science and education",
 "A08": "Society", "A09": "Advanced technology", "A10": "Synthesis and reference",
 "B01": "Arctic and subarctic", "B02": "Boreal", "B03": "Continental and prairie",
 "B04": "Maritime", "B05": "Mediterranean", "B06": "Rainforest", "B07": "Savanna",
 "B08": "Desert and semi-arid", "B09": "Mountains", "B10": "Coastal and island",
 "B11": "Urban and industrial",
 "C01": "Nuclear and fallout", "C02": "Pandemic", "C03": "Electromagnetic and grid disruption",
 "C04": "Solar storms", "C05": "Volcanic", "C06": "Impact", "C07": "Prolonged cooling",
 "C08": "Warming and desertification", "C09": "Flooding and sea-level rise",
 "C10": "Ecological and agricultural collapse", "C11": "Industrial contamination",
 "C12": "Economic and government collapse", "C13": "Compound events",
 "D01": "Tools", "D02": "Natural resources", "D03": "Medical and veterinary",
 "D04": "Engineering", "D05": "Agriculture", "D06": "Industrial manufacturing",
 "D07": "Recovery atlas", "D08": "Pocket manual", "D09": "Education and apprenticeship",
 "D10": "Community planning",
}
STALL_HOURS = 3


def git_time(*paths):
    """Latest commit time (UTC) touching any of the paths, or None."""
    # Commits by the cross tasks (subject starts "X17:" ... "X20:") are not writer progress.
    out = subprocess.run(["git", "log", "-1", "--format=%ct", "--invert-grep",
                          "--grep=^X[0-9][0-9]*[: ]", "--", *paths],
                         capture_output=True, text=True).stdout.strip()
    return datetime.datetime.fromtimestamp(int(out), datetime.timezone.utc) if out else None


def writers():
    """Map volume -> writer task from the heading line of status/W*.md and status/T[1-5].md."""
    m = {}
    hints = {"T1": "A01-A10", "T2": "B01-B11", "T3": "C01-C07", "T4": "C08-C13 D01 D02", "T5": "D03-D10"}
    files = sorted(glob.glob("status/W*.md")) + [f"status/T{i}.md" for i in range(1, 6) if os.path.exists(f"status/T{i}.md")]
    for f in files:
        task = os.path.basename(f)[:-3]
        with open(f) as fh:
            head = fh.readline()
        if task in hints:
            head += " " + hints[task]
        for a, b in re.findall(r"\b([ABCD]\d\d)\s*(?:-|to)\s*([ABCD]?\d\d)\b", head):
            lo, hi = int(a[1:]), int(b[-2:])
            for n in range(lo, hi + 1):
                m[f"{a[0]}{n:02d}"] = task
        for v in re.findall(r"\b([ABCD]\d\d)\b", head):
            m[v] = task
    return m


def plan_rows(path):
    """Status cell of every chapter row in the plan's chapter table(s)."""
    lines = open(path).read().split("\n")
    out = []
    for i, l in enumerate(lines):
        if not (l.startswith("|") and "Status" in l):
            continue
        cols = [c.strip() for c in l.strip().strip("|").split("|")]
        if "Status" not in cols or not re.match(r"(No\.?|#|Ch\.?|Chapter)$", cols[0]):
            continue
        si = cols.index("Status")
        for r in lines[i + 2:]:
            if not r.startswith("|"):
                break
            c = [x.strip() for x in r.strip().strip("|").split("|")]
            # A stray extra "|" in a row shifts the columns: if the Status cell does not
            # hold a status word, take the last cell that does.
            cell = c[si] if si < len(c) else "?"
            if not re.match(r"(TODO|PART|DONE)", cell, re.I):
                hits = [x for x in c if re.match(r"(TODO|PART \d|DONE)\b", x, re.I)]
                cell = hits[-1] if hits else cell
            out.append(cell)
    return out


def main():
    now = datetime.datetime.now(datetime.timezone.utc)
    w = writers()
    rows, stalled, tot = [], [], [0, 0, 0, 0]
    for v, title in VOLS.items():
        d = f"manuscript/{v}"
        plan = f"{d}/PLAN.md"
        task = w.get(v, "not logged")
        if not os.path.exists(plan):
            rows.append(f"| {v} | {title} | {task} | 0 | 0 | 0 | 0 | NO PLAN | - |")
            continue
        st = plan_rows(plan)
        planned = len(st)
        done = sum(1 for s in st if s.upper().startswith("DONE"))
        part = sum(1 for s in st if s.upper().startswith("PART"))
        written = len([f for f in glob.glob(f"{d}/ch[0-9][0-9]-*.md")
                       if not re.search(r"-part\d+\.md$", f)])
        text = open(plan).read()
        if re.search(r"^VOLUME STATUS: DONE", text, re.M):
            status = "DONE"
        elif done or part or written:
            status = "IN PROGRESS"
        else:
            status = "PLANNED"
        last = git_time(d)
        age = (now - last).total_seconds() / 3600 if last else None
        rows.append(f"| {v} | {title} | {task} | {planned} | {written} | {part} | {done} | {status} | "
                    f"{last.strftime('%Y-%m-%dT%H:%MZ') if last else '-'} |")
        tot[0] += planned; tot[1] += written; tot[2] += part; tot[3] += done
        if status != "DONE" and task in w.values() and age is not None and age >= STALL_HOURS:
            stalled.append(f"- {v} ({task}): last commit under `{d}/` "
                           f"{last.strftime('%Y-%m-%dT%H:%MZ')}, {age:.1f} h ago; {done} of {planned} chapters DONE.")
    # A writer that exists but has pushed nothing anywhere for STALL_HOURS.
    for task in sorted(set(w.values())):
        vols = [v for v in VOLS if w.get(v) == task]
        t = git_time(f"status/{task}.md", *[f"manuscript/{v}" for v in vols])
        if t and (now - t).total_seconds() / 3600 >= STALL_HOURS and not any(task in s for s in stalled):
            stalled.append(f"- {task} ({', '.join(vols)}): no commit to its log or volumes since "
                           f"{t.strftime('%Y-%m-%dT%H:%MZ')}.")
    n_plan = sum(1 for r in rows if "NO PLAN" not in r)
    n_done = sum(1 for r in rows if r.split("|")[8].strip() == "DONE")
    out = [
        "# Master status: 44 volumes",
        "",
        f"Rebuilt {now.strftime('%Y-%m-%dT%H:%MZ')} by task T6 with `registers/build_master_status.py`. "
        "Do not edit by hand: the next run overwrites it.",
        "",
        "How to read it. Planned = chapter rows in `manuscript/<VOL>/PLAN.md`. Written = `chNN-*.md` chapter "
        "files present (part files not counted). Part = chapters whose plan status is PART n. DONE = chapters "
        "whose plan status is DONE. Volume status is DONE only when PLAN.md carries the line "
        "`VOLUME STATUS: DONE`. Last progress = latest commit under `manuscript/<VOL>/` (UTC), not counting commits by the cross tasks X17 to X20. "
        "Writer = the task whose `status/W*.md` or `status/T1-T5.md` heading names the volume.",
        "",
        f"Totals: {n_plan} of 44 volumes planned, {n_done} DONE. Chapters: {tot[0]} planned, "
        f"{tot[1]} written, {tot[2]} in parts, {tot[3]} DONE.",
        "",
        "| Vol | Title | Writer | Planned | Written | Part | DONE | Volume status | Last progress |",
        "|---|---|---|---|---|---|---|---|---|",
        *rows,
        "",
        "## Stalled",
        "",
        f"A volume is listed when its writer task exists and nothing has been committed under its folder for "
        f"{STALL_HOURS} hours while it is not DONE.",
        "",
        *(stalled or ["None this run."]),
        "",
    ]
    nolog = [v for v in VOLS if v not in w]
    if nolog:
        out += ["## No writer log yet", "",
                "No `status/W*.md` heading names these volumes, so no writer task is known to exist for them: "
                + ", ".join(nolog) + ".", ""]
    open("registers/MASTER-STATUS.md", "w").write("\n".join(out))


if __name__ == "__main__":
    main()
