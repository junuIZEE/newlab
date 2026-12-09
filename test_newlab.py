import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

with TemporaryDirectory() as temp:
    home = Path(temp)
    course = home / "Documents/NUST/DSA"
    (course / "Lab11").mkdir(parents=True)
    template = home / "Templates/NUST/Lab-X-DSA.docx"
    template.parent.mkdir(parents=True)
    template.write_bytes(b"report")
    source = home / "Downloads/handout.PDF"
    source.parent.mkdir()
    source.write_bytes(b"handout")
    command = [Path(__file__).resolve().with_name("newlab"), "dsa"]
    env = dict(os.environ, HOME=temp)
    fake = home / "codex"
    fake.write_text("""#!/usr/bin/env python3
import sys
from pathlib import Path
from zipfile import ZipFile
task = sys.stdin.read()
assert 'gpt-6.1-terra' in sys.argv and 'model_reasoning_effort="low"' in sys.argv
assert '# SCREENSHOT RULES' in task
assert next(Path.cwd().glob('handout.*')).name in task
assert Path('template.docx').exists() == ('Data Structures' in task)
with ZipFile('solved.docx', 'w') as archive:
    archive.writestr('word/document.xml', '<document/>')
""")
    fake.chmod(0o755)
    env["PATH"] = temp + os.pathsep + env["PATH"]
    subprocess.run(command, env=env, check=True)
    assert (course / "Lab12/Lab12-DSA-solved.docx").is_file()
    assert (course / "Lab12/handout.PDF").read_bytes() == b"handout"
    assert not source.exists()
    assert (course / "Lab12/Lab-12-DSA.docx").read_bytes() == template.read_bytes()
    external = home / "handout.PDF"
    external.write_bytes(b"external")
    subprocess.run(command + ["-f", external], env=env, check=True)
    assert (course / "Lab13/handout.PDF").is_file()
    assert external.read_bytes() == b"external"
    source.write_bytes(b"next")
    blocked = course / "Lab14"
    blocked.touch()
    assert subprocess.run(command + ["-f", source], env=env).returncode != 0
    assert source.read_bytes() == b"next"
    blocked.unlink()
    env["PATH"] = str(command[0].parent) + os.pathsep + env["PATH"]
    subprocess.run(
        ["bash", "-ec", 'source "$1"; newlab; [[ $PWD == "$HOME/Documents/NUST/DSA/Lab14" ]]',
         "bash", command[0].with_suffix(".bash")],
        input="DSA\n\ny\n", text=True, env=env, check=True,
    )
    assert not source.exists()

    cn = course.parent / "CN"
    cn.mkdir()
    handout = source.with_name("Lab-1-CN.docx")
    handout.write_bytes(b"network lab")
    subprocess.run([command[0], "cn"], env=env, check=True)
    saved = cn / "Lab1" / handout.name
    assert (saved.parent / "Lab1-CN-solved.docx").is_file()
    assert saved.read_bytes() == b"network lab" and not handout.exists()
    fake.write_text("#!/bin/sh\nexit 1\n")
    failed = subprocess.run([command[0], "cn", "-f", external], env=env)
    assert failed.returncode and (cn / "Lab2/handout.PDF").is_file()
    assert not (cn / "Lab2/Lab2-CN-solved.docx").exists()

    # Flags work in any order; each case checks the model and effort the solver receives.
    for number, (flags, binary, expected) in enumerate([
        (["-cl", "-mid", "dsa"], "claude", ["claude-sonnet-5-5", "high", '"failIfUnavailable": true']),
        (["-high", "dsa", "-co"], "codex", ["gpt-6.2-astra", 'model_reasoning_effort="low"']),
        (["dsa", "-cl", "-high"], "claude", ["claude-opus-5-5", "medium", '"enabled": true']),
        (["-mid", "-co", "dsa"], "codex", ["gpt-6.2-sol", 'model_reasoning_effort="medium"']),
    ], start=15):
        fake = home / binary
        fake.write_text(f"""#!/usr/bin/env python3
import sys
from zipfile import ZipFile
sys.stdin.read()
assert all(any(item == arg or item in arg and arg.startswith('{{') for arg in sys.argv)
           for item in {expected!r}), sys.argv
with ZipFile('solved.docx', 'w') as archive:
    archive.writestr('word/document.xml', '<document/>')
""")
        fake.chmod(0o755)
        source.write_bytes(b"tier")
        subprocess.run([command[0], "-f", source, *flags], env=env, check=True)
        assert (course / f"Lab{number}/Lab{number}-DSA-solved.docx").is_file()
        assert not source.exists()
    conflict = subprocess.run([command[0], "dsa", "-co", "-cl"], env=env, capture_output=True)
    assert conflict.returncode != 0

    # -x only files the handout; the lab number comes from the file name or the document text.
    downloads = source.parent
    def file_lab(name, course_name, content=b"x"):
        handout = downloads / name
        handout.write_bytes(content) if isinstance(content, bytes) else content(handout)
        subprocess.run([command[0], course_name, "-x"], env=env, check=True)
        assert not handout.exists()
    file_lab("Lab 30.pdf", "dsa")
    assert (course / "Lab30/Lab 30.pdf").is_file() and (course / "Lab30/Lab-30-DSA.docx").is_file()
    assert not list((course / "Lab30").glob("*solved*"))
    file_lab("Lab 30 again.pdf", "dsa")
    assert (course / "Lab31 (Lab 30)/Lab 30 again.pdf").is_file()
    file_lab("Lab_30_third.pdf", "dsa")
    assert (course / "Lab32 (Lab 30)").is_dir()
    def docx(path):
        with ZipFile(path, "w") as archive:
            archive.writestr("word/document.xml", "<w:p><w:t>Lab</w:t><w:t> No. 7: Trees</w:t></w:p>")
    file_lab("handout.docx", "cn", docx)
    assert (cn / "Lab7/handout.docx").is_file()
    file_lab("notes.PDF", "dsa")  # no number anywhere: next after the highest
    assert (course / "Lab33/notes.PDF").is_file()

    # `set` moves the course root, creating it; a new course folder is made on demand.
    (home / "Templates/NUST/Lab-x-NEW.docx").write_bytes(b"t")
    set_run = subprocess.run([command[0], "set", "Foo/Bar/"], env=env, capture_output=True, text=True, check=True)
    assert (home / "Foo/Bar").is_dir() and set_run.stdout == ""
    file_lab("Lab 2.pdf", "new")
    assert (home / "Foo/Bar/new/Lab2/Lab 2.pdf").is_file()
    assert subprocess.run([command[0], "../x", "-x"], env=env).returncode != 0

    # -x files a handout for a course with no template; solving it still needs one.
    file_lab("Lab 4.pdf", "SE")
    assert sorted(p.name for p in (home / "Foo/Bar/SE/Lab4").iterdir()) == ["Lab 4.pdf"]
    assert subprocess.run([command[0], "se", "-f", external], env=env).returncode != 0

    # A saved courses folder that disappeared is an error, not silently recreated.
    (home / "Foo/Bar").rename(home / "Foo/Unplugged")
    missing = subprocess.run([command[0], "dsa", "-x", "-f", external], env=env, capture_output=True, text=True)
    assert missing.returncode and "newlab set" in missing.stderr and not (home / "Foo/Bar").exists()
    # An empty setting falls back to the default folder instead of the current directory.
    (home / ".config/newlab/root").write_text("\n")
    file_lab("Lab 40.pdf", "dsa")
    assert (course / "Lab40/Lab 40.pdf").is_file()
