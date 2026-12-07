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
    subprocess.run(command, env=env, check=True)
    assert (course / "Lab12/handout.PDF").read_bytes() == source.read_bytes()
    assert (course / "Lab12/Lab-12-DSA.docx").read_bytes() == template.read_bytes()
    subprocess.run(command + [source], env=env, check=True)
    assert (course / "Lab13/handout.PDF").is_file()
    env["PATH"] = str(command[0].parent) + os.pathsep + env["PATH"]
    subprocess.run(
        ["bash", "-ec", 'source "$1"; newlab; [[ $PWD == "$HOME/Documents/NUST/DSA/Lab14" ]]',
         "bash", command[0].with_suffix(".bash")],
        input="DSA\n\ny\n", text=True, env=env, check=True,
    )
