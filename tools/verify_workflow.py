"""Execute real n8n and validate the final domain response, not only its exit code."""

import json
import shutil
import subprocess
from pathlib import Path


def main() -> None:
    docker = shutil.which("docker")
    if docker is None:
        raise RuntimeError("Docker CLI is required")
    runtime = Path(".runtime")
    runtime.mkdir(exist_ok=True)
    command = [
        docker,
        "compose",
        "-f",
        "infra/compose.yaml",
        "run",
        "--rm",
        "--name",
        "ai-fabric-workflow-check",
        "n8n",
    ]
    log_path = runtime / "n8n-output.log"
    with log_path.open("w") as log:
        try:
            subprocess.run(  # noqa: S603 -- fixed local command, no shell
                command,
                stdout=log,
                stderr=subprocess.STDOUT,
                text=True,
                timeout=300,
                check=True,
            )
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError):
            subprocess.run(  # noqa: S603 -- only the task's fixed ephemeral container
                [docker, "logs", "ai-fabric-workflow-check"],
                stdout=log,
                stderr=subprocess.STDOUT,
                timeout=30,
                check=False,
            )
            subprocess.run(  # noqa: S603 -- bounded cleanup of this task's container
                [docker, "kill", "ai-fabric-workflow-check"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=30,
                check=False,
            )
            raise
    raw_output = log_path.read_text()
    decoder = json.JSONDecoder()
    execution = None
    for index, character in enumerate(raw_output):
        if character != "{":
            continue
        try:
            candidate, _ = decoder.raw_decode(raw_output[index:])
        except ValueError:
            continue
        if isinstance(candidate, dict) and "data" in candidate:
            execution = candidate
            break
    if execution is None:
        raise RuntimeError("n8n did not return execution data; inspect local runtime log")
    data = execution["data"]["resultData"]
    if data.get("error"):
        raise RuntimeError("n8n workflow execution failed")
    answer = data["runData"]["Get cited extracts"][-1]["data"]["main"][0][0]["json"]
    if answer["sources"][0]["document"]["document_id"] != "n8n-example":
        raise RuntimeError("n8n returned the wrong source")
    if "Workflows call bounded" not in answer["answer"]:
        raise RuntimeError("n8n did not return the expected cited extract")
    output = Path("benchmarks/results/n8n.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(
            {
                "status": "passed",
                "nodes": list(data["runData"]),
                "source_id": "n8n-example",
                "mode": answer["mode"],
            },
            indent=2,
        )
        + "\n"
    )
    print(output)


if __name__ == "__main__":
    main()
