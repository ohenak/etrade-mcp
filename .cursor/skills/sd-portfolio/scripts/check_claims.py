#!/usr/bin/env python3
"""Find conflicts between feature branches of one repository.

Each branch has a claim file docs/<feature>/claims.tsv with the columns kind, item, note.
kind is "path" (a file, a folder that ends with "/", or a pattern with * ? [) or "shared" (a name).
The folder docs/<feature>/ is always a claim of its feature.
A feature is given as <branch> or as <branch>=<feature>.
  <branch>            the claim file must be in the changes of the branch from the base.
  <branch>=<feature>  the claim file is docs/<feature>/claims.tsv on the branch. Use this form for a feature
                      that continues on its branch after a merge, when its claim file is in the base.
Do not give a branch that is merged and has no more work.
--external names a branch with no claim file. Only its changed files are compared with the claims.
A rename counts as a change of the old path and of the new path.

Output lines (tab-separated), then "conflicts: N":
  CLAIM      branch-1  branch-2  item-1  item-2   two branches claim paths that overlap
  SHARED     branch-1  branch-2  item             two branches claim the same shared item
  WRITE      branch    file      owner   item     a branch changed a file that a different branch claims
  UNCLAIMED  branch    file                       a branch changed a file that it did not claim
  ERROR      message                              incorrect input
Exit code: 0 no conflict, 1 one or more conflicts, 2 incorrect input.
"""
import argparse, fnmatch, re, subprocess, sys

CLAIM_FILE = re.compile(r"^docs/([^/]+)/claims\.tsv$")
WILD = re.compile(r"[*?\[]")


class InputError(Exception):
    pass


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode != 0:
        raise InputError(f"git {' '.join(args)}: {r.stderr.decode(errors='replace').strip()}")
    try:
        return r.stdout.decode("utf-8")
    except UnicodeDecodeError:
        raise InputError(f"git {' '.join(args)}: the output is not UTF-8")


def changed_files(repo, base, branch):
    """The files that the branch changed from the base. A rename gives the old path and the new path."""
    out = git(repo, "diff", "--name-only", "--no-renames", "-z", f"{base}...{branch}")
    return [f for f in out.split("\0") if f]


def matches(claim, path):
    """True if the path claim includes the file path. An exact name wins over the pattern characters."""
    if path == claim:
        return True
    if claim.endswith("/"):
        return path.startswith(claim)
    if WILD.search(claim):
        return fnmatch.fnmatchcase(path, claim)
    return path == claim


def overlap(a, b):
    """True if two path claims can include the same file. A pattern gives a cautious result."""
    if a == b:
        return True
    wa, wb = bool(WILD.search(a)), bool(WILD.search(b))
    if not wa and not wb:
        return matches(a, b) or matches(b, a)
    if wa and wb:
        a, b = WILD.split(a)[0], WILD.split(b)[0]
        return a.startswith(b) or b.startswith(a)
    pattern, other = (a, b) if wa else (b, a)
    if not other.endswith("/"):
        return fnmatch.fnmatchcase(other, pattern)
    literal = WILD.split(pattern)[0]
    return literal.startswith(other) or other.startswith(literal)


def read_branch(repo, base, branch, feature):
    changed = changed_files(repo, base, branch)
    paths, shared = [], []
    if feature:
        files = [f"docs/{feature}/claims.tsv"]
        if not CLAIM_FILE.match(files[0]):
            raise InputError(f"{branch}={feature}: the feature name must be one folder name")
        if subprocess.run(["git", "-C", repo, "cat-file", "-e", f"{branch}:{files[0]}"], capture_output=True).returncode:
            raise InputError(f"{branch}: no claim file {files[0]}")
    else:
        files = [f for f in changed if CLAIM_FILE.match(f)]
    if not files:
        raise InputError(f"{branch}: no claim file docs/<feature>/claims.tsv in its changes from {base}. "
                         "If the branch is merged, remove it from the command. "
                         "If the feature continues after a merge, use the form <branch>=<feature>")
    for f in files:
        paths.append(f"docs/{CLAIM_FILE.match(f).group(1)}/")
        for n, line in enumerate(git(repo, "show", f"{branch}:{f}").splitlines(), 1):
            if not line.strip() or line.startswith("#") or line.startswith("kind\t"):
                continue
            cells = line.split("\t")
            kind, item = cells[0].strip(), cells[1].strip() if len(cells) > 1 else ""
            if kind not in ("path", "shared") or not item:
                raise InputError(f"{branch}:{f}:{n}: the line needs the kind path or shared, a tab, and an item")
            (paths if kind == "path" else shared).append(item)
    return {"branch": branch, "changed": changed, "paths": paths, "shared": shared, "files": tuple(files)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=".")
    ap.add_argument("--base", required=True, help="the branch that the features start from, for example main")
    ap.add_argument("--external", action="append", default=[], metavar="BRANCH",
                    help="a branch with no claim file that you do not control; you can repeat this option")
    ap.add_argument("branches", nargs="+")
    try:
        args = ap.parse_args()
    except SystemExit as e:
        return 2 if e.code else 0
    try:
        def commit(name):
            return git(args.repo, "rev-parse", "--verify", "--quiet", name + "^{commit}").strip()

        commit(args.base)
        def resolves(name):
            return subprocess.run(["git", "-C", args.repo, "rev-parse", "--verify", "--quiet", name + "^{commit}"],
                                  capture_output=True).returncode == 0

        seen, data, external = set(), [], []
        for arg in args.branches:
            # A name that is a branch is a branch, also when it contains "=".
            b, feature = (arg, "") if "=" not in arg or resolves(arg) else arg.rsplit("=", 1)
            one = read_branch(args.repo, args.base, b, feature)
            key = (commit(b), one["files"])  # one commit with one claim file is one feature, whatever its name
            if key not in seen:
                seen.add(key)
                data.append(one)
        for b in dict.fromkeys(args.external):
            external.append({"branch": b, "changed": changed_files(args.repo, args.base, b)})
    except InputError as e:
        print(f"ERROR\t{e}")
        return 2
    out = []
    for e in external:
        out += [("WRITE", e["branch"], f, b["branch"], p) for f in e["changed"] for b in data for p in b["paths"]
                if matches(p, f)]
    for i, a in enumerate(data):
        for b in data[i + 1:]:
            out += [("CLAIM", a["branch"], b["branch"], p, q) for p in a["paths"] for q in b["paths"] if overlap(p, q)]
            out += [("SHARED", a["branch"], b["branch"], s) for s in a["shared"] if s in b["shared"]]
    for a in data:
        for f in a["changed"]:
            owners = [(b["branch"], p) for b in data if b is not a for p in b["paths"] if matches(p, f)]
            out += [("WRITE", a["branch"], f, o, p) for o, p in owners]
            if not owners and not any(matches(p, f) for p in a["paths"]):
                out.append(("UNCLAIMED", a["branch"], f))
    for row in out:
        print("\t".join(row))
    print(f"conflicts: {len(out)}")
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main())
