"""Tests of check_claims.py. Each test builds a git repository in a temporary folder."""
import pathlib, subprocess, sys, tempfile, unittest

SCRIPT = pathlib.Path(__file__).resolve().parent / "check_claims.py"


def git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


class Repo:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = pathlib.Path(self.tmp.name)
        git(self.path, "init", "-q", "-b", "main")
        git(self.path, "config", "user.email", "t@example.invalid")
        git(self.path, "config", "user.name", "t")
        self.write("README.md", "base\n")
        self.commit("base")

    def write(self, name, text):
        f = self.path / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text)

    def commit(self, msg):
        git(self.path, "add", "-A")
        git(self.path, "commit", "-q", "-m", msg)

    def feature(self, name, claims, files=(), header="kind\titem\tnote\n"):
        """Make branch feat/<name> from main with a claim file and changed files."""
        git(self.path, "checkout", "-q", "-b", f"feat/{name}", "main")
        if claims is not None:
            self.write(f"docs/{name}/claims.tsv", header + "".join(f"{k}\t{i}\t\n" for k, i in claims))
        for f in files:
            self.write(f, name + "\n")
        self.commit(name)
        git(self.path, "checkout", "-q", "main")
        return f"feat/{name}"

    def check(self, *args):
        r = subprocess.run([sys.executable, str(SCRIPT), "--repo", str(self.path), "--base", "main", *args],
                           capture_output=True, text=True)
        return r.returncode, r.stdout


class CheckClaims(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.addCleanup(self.r.tmp.cleanup)

    def test_prop1_same_path(self):
        a = self.r.feature("a", [("path", "src/x.ts")])
        b = self.r.feature("b", [("path", "src/x.ts")])
        code, out = self.r.check(a, b)
        self.assertEqual(code, 1)
        self.assertIn("CLAIM\t", out)

    def test_prop2_folder_and_file(self):
        a = self.r.feature("a", [("path", "src/")])
        b = self.r.feature("b", [("path", "src/deep/y.ts")])
        code, out = self.r.check(a, b)
        self.assertEqual(code, 1)
        self.assertIn("CLAIM\t", out)

    def test_prop2_name_prefix_is_not_a_folder(self):
        a = self.r.feature("a", [("path", "src/x.ts")])
        b = self.r.feature("b", [("path", "src/x.tsx")])
        self.assertEqual(self.r.check(a, b)[0], 0)

    def test_prop3_same_shared_item(self):
        a = self.r.feature("a", [("shared", "schema-version")])
        b = self.r.feature("b", [("shared", "schema-version")])
        code, out = self.r.check(a, b)
        self.assertEqual(code, 1)
        self.assertIn("SHARED\t", out)

    def test_prop4_write_in_the_claim_of_a_different_branch(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts"])
        b = self.r.feature("b", [("path", "src/b/")], ["src/b/two.ts", "src/a/one.ts"])
        code, out = self.r.check(a, b)
        self.assertEqual(code, 1)
        self.assertIn("WRITE\t", out)
        self.assertIn("src/a/one.ts", out)

    def test_prop5_unclaimed_write(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts", "other/z.ts"])
        b = self.r.feature("b", [("path", "src/b/")], ["src/b/two.ts"])
        code, out = self.r.check(a, b)
        self.assertEqual(code, 1)
        self.assertIn("UNCLAIMED\t", out)
        self.assertIn("other/z.ts", out)

    def test_prop6_disjoint(self):
        a = self.r.feature("a", [("path", "src/a/"), ("shared", "schema-version")], ["src/a/one.ts"])
        b = self.r.feature("b", [("path", "src/b/"), ("path", "web/*.css")], ["src/b/two.ts", "web/site.css"])
        code, out = self.r.check(a, b)
        self.assertEqual((code, out.strip().splitlines()[-1]), (0, "conflicts: 0"))

    def test_prop6_own_feature_folder_needs_no_claim(self):
        a = self.r.feature("a", [("path", "src/a/")], ["docs/a/decisions.tsv"])
        b = self.r.feature("b", [("path", "src/b/")])
        self.assertEqual(self.r.check(a, b)[0], 0)

    def test_prop7_no_claim_file(self):
        a = self.r.feature("a", [("path", "src/a/")])
        b = self.r.feature("b", None, ["src/b/two.ts"])
        code, out = self.r.check(a, b)
        self.assertEqual(code, 2)
        self.assertIn("ERROR\t", out)

    def test_prop7_unknown_kind(self):
        a = self.r.feature("a", [("path", "src/a/")])
        b = self.r.feature("b", [("file", "src/b/")])
        code, out = self.r.check(a, b)
        self.assertEqual(code, 2)
        self.assertIn("ERROR\t", out)

    def test_prop7_unknown_branch(self):
        a = self.r.feature("a", [("path", "src/a/")])
        code, out = self.r.check(a, "feat/none")
        self.assertEqual(code, 2)
        self.assertIn("ERROR\t", out)

    # The tests below come from the findings of the independent review.

    def base_file(self, name):
        self.r.write(name, "base\n")
        self.r.commit("base file")

    def test_prop9_rename_out_of_the_claim_of_a_different_branch(self):
        self.base_file("web/a/x.ts")
        a = self.r.feature("a", [("path", "web/a/")])
        git(self.r.path, "checkout", "-q", "-b", "feat/b", "main")
        self.r.write("docs/b/claims.tsv", "kind\titem\tnote\npath\tweb/b/\t\n")
        (self.r.path / "web/b").mkdir()
        git(self.r.path, "mv", "web/a/x.ts", "web/b/x.ts")
        self.r.commit("b")
        git(self.r.path, "checkout", "-q", "main")
        code, out = self.r.check(a, "feat/b")
        self.assertEqual(code, 1)
        self.assertIn("WRITE\tfeat/b\tweb/a/x.ts", out)

    def test_prop10_external_branch_writes_a_claimed_file(self):
        a = self.r.feature("a", [("path", "src/shared.ts")])
        git(self.r.path, "checkout", "-q", "-b", "other", "main")
        self.r.write("src/shared.ts", "other\n")
        self.r.write("src/free.ts", "other\n")
        self.r.commit("other")
        git(self.r.path, "checkout", "-q", "main")
        code, out = self.r.check(a, "--external", "other")
        self.assertEqual(code, 1)
        self.assertIn("WRITE\tother\tsrc/shared.ts\tfeat/a", out)
        self.assertNotIn("UNCLAIMED", out)

    def test_prop12_path_that_is_not_ascii(self):
        a = self.r.feature("a", [("path", "web/數據.ts")], ["web/數據.ts"])
        code, out = self.r.check(a)
        self.assertEqual((code, out.strip()), (0, "conflicts: 0"))

    def test_prop12_feature_name_that_is_not_ascii(self):
        a = self.r.feature("功能", [("path", "src/a/")], ["src/a/one.ts"])
        self.assertEqual(self.r.check(a)[0], 0)

    def test_prop7_claim_file_that_is_not_utf8(self):
        git(self.r.path, "checkout", "-q", "-b", "feat/a", "main")
        f = self.r.path / "docs/a/claims.tsv"
        f.parent.mkdir(parents=True)
        f.write_bytes(b"kind\titem\tnote\npath\tsrc/a/\t\xa4\xa4\xa4\xe5\n")
        self.r.commit("a")
        git(self.r.path, "checkout", "-q", "main")
        code, out = self.r.check("feat/a")
        self.assertEqual(code, 2)
        self.assertIn("ERROR\t", out)

    def test_prop11_merged_branch_with_no_feature_name_is_an_error(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts"])
        b = self.r.feature("b", [("path", "src/b/")], ["src/b/two.ts"])
        git(self.r.path, "merge", "-q", "--no-ff", "-m", "merge a", a)
        code, out = self.r.check(a, b)
        self.assertEqual(code, 2)
        self.assertIn("ERROR\t", out)
        self.assertEqual(self.r.check(b), (0, "conflicts: 0\n"))

    def test_prop11_no_claim_file_of_its_own_is_an_error_when_the_base_has_a_similar_name(self):
        a = self.r.feature("billing", [("path", "src/billing/")], ["src/billing/one.ts"])
        git(self.r.path, "merge", "-q", "--no-ff", "-m", "merge", a)
        git(self.r.path, "checkout", "-q", "-b", "fix/billing", "main")
        self.r.write("src/billing/x.ts", "fix\n")
        self.r.commit("fix")
        git(self.r.path, "checkout", "-q", "main")
        code, out = self.r.check("fix/billing")
        self.assertEqual(code, 2)
        self.assertIn("ERROR\t", out)

    def test_prop14_continued_feature_with_no_new_commit(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts"])
        b = self.r.feature("b", [("path", "src/b/")], ["src/b/two.ts"])
        git(self.r.path, "merge", "-q", "--no-ff", "-m", "merge a", a)
        git(self.r.path, "branch", "-q", "-f", a, "main")
        self.assertEqual(self.r.check(a + "=a", b), (0, "conflicts: 0\n"))

    def test_prop14_continued_feature_still_blocks_a_write_in_its_claim(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts"])
        b = self.r.feature("b", [("path", "src/b/")], ["src/b/two.ts", "src/a/new.ts"])
        git(self.r.path, "merge", "-q", "--no-ff", "-m", "merge a", a)
        code, out = self.r.check(a + "=a", b)
        self.assertEqual(code, 1)
        self.assertIn("WRITE\tfeat/b\tsrc/a/new.ts\tfeat/a", out)

    def test_prop14_feature_name_with_no_claim_file(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts"])
        code, out = self.r.check(a + "=none")
        self.assertEqual(code, 2)
        self.assertIn("ERROR\t", out)

    def test_prop6_one_commit_with_a_tag_and_a_commit_id(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts"])
        git(self.r.path, "tag", "t1", a)
        sha = subprocess.run(["git", "-C", str(self.r.path), "rev-parse", a], capture_output=True, text=True).stdout.strip()
        self.assertEqual(self.r.check(a, "t1", sha)[0], 0)

    def test_prop6_one_branch_with_two_names(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts"])
        self.assertEqual(self.r.check(a, "refs/heads/feat/a")[0], 0)

    # The tests below come from the findings of review round 2.

    def test_prop7_branch_with_no_commit_is_not_merged(self):
        git(self.r.path, "branch", "feat/a", "main")
        git(self.r.path, "branch", "feat/b", "main")
        code, out = self.r.check("feat/a", "feat/b")
        self.assertEqual(code, 2)
        self.assertIn("ERROR\t", out)

    def test_prop13_literal_path_with_a_bracket(self):
        a = self.r.feature("a", [("path", "app/[id]/page.tsx")], ["app/[id]/page.tsx"])
        git(self.r.path, "checkout", "-q", "-b", "other", "main")
        self.r.write("app/[id]/page.tsx", "other\n")
        self.r.commit("other")
        git(self.r.path, "checkout", "-q", "main")
        code, out = self.r.check(a, "--external", "other")
        self.assertEqual(code, 1)
        self.assertIn("WRITE\tother\tapp/[id]/page.tsx\tfeat/a", out)
        self.assertNotIn("UNCLAIMED", out)

    def test_prop14_feature_continues_on_its_branch_after_a_merge(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts"])
        git(self.r.path, "merge", "-q", "--no-ff", "-m", "merge a", a)
        git(self.r.path, "checkout", "-q", a)
        self.r.write("src/a/two.ts", "a\n")
        self.r.write("src/z.ts", "a\n")
        self.r.commit("phase 2")
        git(self.r.path, "checkout", "-q", "main")
        code, out = self.r.check(a + "=a")
        self.assertEqual(code, 1)
        self.assertEqual(out.strip().splitlines(), ["UNCLAIMED\tfeat/a\tsrc/z.ts", "conflicts: 1"])

    # The tests below come from the findings of review round 4.

    def test_prop14_two_continued_features_at_one_commit_keep_their_claims(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts"])
        b = self.r.feature("b", [("path", "src/b/")], ["src/b/two.ts"])
        git(self.r.path, "merge", "-q", "--no-ff", "-m", "merge a", a)
        git(self.r.path, "merge", "-q", "--no-ff", "-m", "merge b", b)
        git(self.r.path, "branch", "-q", "-f", a, "main")
        git(self.r.path, "branch", "-q", "-f", b, "main")
        c = self.r.feature("c", [("path", "src/b/x.ts")], ["src/b/x.ts"])
        for args in ((a + "=a", b + "=b", c), (b + "=b", a + "=a", c)):
            code, out = self.r.check(*args)
            self.assertEqual(code, 1, args)
            self.assertIn("CLAIM\tfeat/b\tfeat/c\tsrc/b/\tsrc/b/x.ts", out)
            self.assertIn("WRITE\tfeat/c\tsrc/b/x.ts\tfeat/b", out)

    def test_prop7_feature_name_with_a_slash(self):
        git(self.r.path, "checkout", "-q", "-b", "feat/x", "main")
        self.r.write("docs/x/y/claims.tsv", "kind\titem\tnote\npath\tsrc/x/\t\n")
        self.r.commit("x")
        git(self.r.path, "checkout", "-q", "main")
        code, out = self.r.check("feat/x=x/y")
        self.assertEqual(code, 2)
        self.assertIn("ERROR\t", out)

    def test_prop6_branch_name_with_an_equals_sign(self):
        git(self.r.path, "checkout", "-q", "-b", "feat/k=v", "main")
        self.r.write("docs/k/claims.tsv", "kind\titem\tnote\npath\tsrc/k/\t\n")
        self.r.write("src/k/one.ts", "k\n")
        self.r.commit("k")
        git(self.r.path, "checkout", "-q", "main")
        self.assertEqual(self.r.check("feat/k=v"), (0, "conflicts: 0\n"))

    def test_prop6_one_feature_in_the_two_forms(self):
        a = self.r.feature("a", [("path", "src/a/")], ["src/a/one.ts"])
        self.assertEqual(self.r.check(a, a + "=a"), (0, "conflicts: 0\n"))


if __name__ == "__main__":
    unittest.main()
