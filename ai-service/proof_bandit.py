import subprocess


def run(cmd: str) -> None:
    subprocess.call(cmd, shell=True)  # proof for S4 gate: bandit B602 (high)
