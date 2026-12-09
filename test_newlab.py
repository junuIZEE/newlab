import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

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
        (["-cl", "-mid", "dsa"], "claude", ["claude-sonnet-5-5", "high"]),
        (["-high", "dsa", "-co"], "codex", ["gpt-6.2-astra", 'model_reasoning_effort="low"']),
        (["dsa", "-cl", "-high"], "claude", ["claude-opus-5-5", "medium"]),
        (["-mid", "-co", "dsa"], "codex", ["gpt-6.2-sol", 'model_reasoning_effort="medium"']),
    ], start=15):
        fake = home / binary
        fake.write_text(f"""#!/usr/bin/env python3
import sys
from zipfile import ZipFile
sys.stdin.read()
assert all(item in sys.argv for item in {expected!r}), sys.argv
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
