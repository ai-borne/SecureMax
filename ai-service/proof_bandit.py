import subprocess


def run(cmd: str) -> None:
    subprocess.call(cmd, shell=True)  # noqa: S602  proof for S4 gate: bandit B602 (high)
