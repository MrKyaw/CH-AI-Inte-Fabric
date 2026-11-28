# `tools/verify_workflow.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `1194d7b41b11aca259070d8274d8ee0074a85b32df28401a9f9415fb4ea985c1` · 94 source lines.

[Source](../../../tools/verify_workflow.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Execute real n8n and validate the final domain response, not only its exit code."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import json
```

Load dependencies: `json`. At module initialization.

### Line 4

```text
import shutil
```

Load dependencies: `shutil`. At module initialization.

### Line 5

```text
import subprocess
```

Load dependencies: `subprocess`. At module initialization.

### Line 6

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 7

```text

```

Separate logical steps without changing execution.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text
def main() -> None:
```

Define `main()` with return type `None`.

### Line 10

```text
    docker = shutil.which("docker")
```

Set `docker` from `shutil.which("docker")`. Within `main`.

### Line 11

```text
    if docker is None:
```

Select the branch using `docker is None`. Within `main`.

### Line 12

```text
        raise RuntimeError("Docker CLI is required")
```

Stop this path with `RuntimeError("Docker CLI is required")`; preserve the failure rather than reporting success. Within `main`.

### Line 13

```text
    runtime = Path(".runtime")
```

Set `runtime` from `Path(".runtime")`. Within `main`.

### Line 14

```text
    runtime.mkdir(exist_ok=True)
```

Evaluate `runtime.mkdir(exist_ok=True)` for its documented operation or side effect. Within `main`.

### Line 15

```text
    command = [
```

Set `command` from `&#91;         docker,         "compose",         "-f",         "infra/compose.yaml",         "run",         "--rm",         "--name",         "ai-fabric-workflow-check",         "n8n",     &#93;`. Within `main`.

### Line 16

```text
        docker,
```

Set `command` from `&#91;         docker,         "compose",         "-f",         "infra/compose.yaml",         "run",         "--rm",         "--name",         "ai-fabric-workflow-check",         "n8n",     &#93;`. Within `main`.

### Line 17

```text
        "compose",
```

Set `command` from `&#91;         docker,         "compose",         "-f",         "infra/compose.yaml",         "run",         "--rm",         "--name",         "ai-fabric-workflow-check",         "n8n",     &#93;`. Within `main`.

### Line 18

```text
        "-f",
```

Set `command` from `&#91;         docker,         "compose",         "-f",         "infra/compose.yaml",         "run",         "--rm",         "--name",         "ai-fabric-workflow-check",         "n8n",     &#93;`. Within `main`.

### Line 19

```text
        "infra/compose.yaml",
```

Set `command` from `&#91;         docker,         "compose",         "-f",         "infra/compose.yaml",         "run",         "--rm",         "--name",         "ai-fabric-workflow-check",         "n8n",     &#93;`. Within `main`.

### Line 20

```text
        "run",
```

Set `command` from `&#91;         docker,         "compose",         "-f",         "infra/compose.yaml",         "run",         "--rm",         "--name",         "ai-fabric-workflow-check",         "n8n",     &#93;`. Within `main`.

### Line 21

```text
        "--rm",
```

Set `command` from `&#91;         docker,         "compose",         "-f",         "infra/compose.yaml",         "run",         "--rm",         "--name",         "ai-fabric-workflow-check",         "n8n",     &#93;`. Within `main`.

### Line 22

```text
        "--name",
```

Set `command` from `&#91;         docker,         "compose",         "-f",         "infra/compose.yaml",         "run",         "--rm",         "--name",         "ai-fabric-workflow-check",         "n8n",     &#93;`. Within `main`.

### Line 23

```text
        "ai-fabric-workflow-check",
```

Set `command` from `&#91;         docker,         "compose",         "-f",         "infra/compose.yaml",         "run",         "--rm",         "--name",         "ai-fabric-workflow-check",         "n8n",     &#93;`. Within `main`.

### Line 24

```text
        "n8n",
```

Set `command` from `&#91;         docker,         "compose",         "-f",         "infra/compose.yaml",         "run",         "--rm",         "--name",         "ai-fabric-workflow-check",         "n8n",     &#93;`. Within `main`.

### Line 25

```text
    ]
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 26

```text
    log_path = runtime / "n8n-output.log"
```

Set `log_path` from `runtime / "n8n-output.log"`. Within `main`.

### Line 27

```text
    with log_path.open("w") as log:
```

Enter resource context `log_path.open("w")` and run its cleanup on exit. Within `main`.

### Line 28

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `main`.

### Line 29

```text
            subprocess.run(  # noqa: S603 -- fixed local command, no shell
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed local command, no shell                 command,                 stdout=log,                 stderr=subprocess.STDOUT,                 text=True,                 timeout=300,                 check=True,             )` for its documented operation or side effect. Within `main`.

### Line 30

```text
                command,
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed local command, no shell                 command,                 stdout=log,                 stderr=subprocess.STDOUT,                 text=True,                 timeout=300,                 check=True,             )` for its documented operation or side effect. Within `main`.

### Line 31

```text
                stdout=log,
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed local command, no shell                 command,                 stdout=log,                 stderr=subprocess.STDOUT,                 text=True,                 timeout=300,                 check=True,             )` for its documented operation or side effect. Within `main`.

### Line 32

```text
                stderr=subprocess.STDOUT,
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed local command, no shell                 command,                 stdout=log,                 stderr=subprocess.STDOUT,                 text=True,                 timeout=300,                 check=True,             )` for its documented operation or side effect. Within `main`.

### Line 33

```text
                text=True,
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed local command, no shell                 command,                 stdout=log,                 stderr=subprocess.STDOUT,                 text=True,                 timeout=300,                 check=True,             )` for its documented operation or side effect. Within `main`.

### Line 34

```text
                timeout=300,
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed local command, no shell                 command,                 stdout=log,                 stderr=subprocess.STDOUT,                 text=True,                 timeout=300,                 check=True,             )` for its documented operation or side effect. Within `main`.

### Line 35

```text
                check=True,
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed local command, no shell                 command,                 stdout=log,                 stderr=subprocess.STDOUT,                 text=True,                 timeout=300,                 check=True,             )` for its documented operation or side effect. Within `main`.

### Line 36

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 37

```text
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError):
```

Handle `(subprocess.TimeoutExpired, subprocess.CalledProcessError)` failures in the bounded recovery path. Within `main`.

### Line 38

```text
            subprocess.run(  # noqa: S603 -- only the task's fixed ephemeral container
```

Evaluate `subprocess.run(  # noqa: S603 -- only the task's fixed ephemeral container                 &#91;docker, "logs", "ai-fabric-workflow-check"&#93;,                 stdout=log,                 stderr=subprocess.STDOUT,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 39

```text
                [docker, "logs", "ai-fabric-workflow-check"],
```

Evaluate `subprocess.run(  # noqa: S603 -- only the task's fixed ephemeral container                 &#91;docker, "logs", "ai-fabric-workflow-check"&#93;,                 stdout=log,                 stderr=subprocess.STDOUT,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 40

```text
                stdout=log,
```

Evaluate `subprocess.run(  # noqa: S603 -- only the task's fixed ephemeral container                 &#91;docker, "logs", "ai-fabric-workflow-check"&#93;,                 stdout=log,                 stderr=subprocess.STDOUT,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 41

```text
                stderr=subprocess.STDOUT,
```

Evaluate `subprocess.run(  # noqa: S603 -- only the task's fixed ephemeral container                 &#91;docker, "logs", "ai-fabric-workflow-check"&#93;,                 stdout=log,                 stderr=subprocess.STDOUT,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 42

```text
                timeout=30,
```

Evaluate `subprocess.run(  # noqa: S603 -- only the task's fixed ephemeral container                 &#91;docker, "logs", "ai-fabric-workflow-check"&#93;,                 stdout=log,                 stderr=subprocess.STDOUT,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 43

```text
                check=False,
```

Evaluate `subprocess.run(  # noqa: S603 -- only the task's fixed ephemeral container                 &#91;docker, "logs", "ai-fabric-workflow-check"&#93;,                 stdout=log,                 stderr=subprocess.STDOUT,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 44

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 45

```text
            subprocess.run(  # noqa: S603 -- bounded cleanup of this task's container
```

Evaluate `subprocess.run(  # noqa: S603 -- bounded cleanup of this task's container                 &#91;docker, "kill", "ai-fabric-workflow-check"&#93;,                 stdout=subprocess.DEVNULL,                 stderr=subprocess.DEVNULL,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 46

```text
                [docker, "kill", "ai-fabric-workflow-check"],
```

Evaluate `subprocess.run(  # noqa: S603 -- bounded cleanup of this task's container                 &#91;docker, "kill", "ai-fabric-workflow-check"&#93;,                 stdout=subprocess.DEVNULL,                 stderr=subprocess.DEVNULL,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 47

```text
                stdout=subprocess.DEVNULL,
```

Evaluate `subprocess.run(  # noqa: S603 -- bounded cleanup of this task's container                 &#91;docker, "kill", "ai-fabric-workflow-check"&#93;,                 stdout=subprocess.DEVNULL,                 stderr=subprocess.DEVNULL,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 48

```text
                stderr=subprocess.DEVNULL,
```

Evaluate `subprocess.run(  # noqa: S603 -- bounded cleanup of this task's container                 &#91;docker, "kill", "ai-fabric-workflow-check"&#93;,                 stdout=subprocess.DEVNULL,                 stderr=subprocess.DEVNULL,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 49

```text
                timeout=30,
```

Evaluate `subprocess.run(  # noqa: S603 -- bounded cleanup of this task's container                 &#91;docker, "kill", "ai-fabric-workflow-check"&#93;,                 stdout=subprocess.DEVNULL,                 stderr=subprocess.DEVNULL,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 50

```text
                check=False,
```

Evaluate `subprocess.run(  # noqa: S603 -- bounded cleanup of this task's container                 &#91;docker, "kill", "ai-fabric-workflow-check"&#93;,                 stdout=subprocess.DEVNULL,                 stderr=subprocess.DEVNULL,                 timeout=30,                 check=False,             )` for its documented operation or side effect. Within `main`.

### Line 51

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 52

```text
            raise
```

Stop this path with `no value`; preserve the failure rather than reporting success. Within `main`.

### Line 53

```text
    raw_output = log_path.read_text()
```

Set `raw_output` from `log_path.read_text()`. Within `main`.

### Line 54

```text
    decoder = json.JSONDecoder()
```

Set `decoder` from `json.JSONDecoder()`. Within `main`.

### Line 55

```text
    execution = None
```

Set `execution` from `None`. Within `main`.

### Line 56

```text
    for index, character in enumerate(raw_output):
```

Process each `index, character` from `enumerate(raw_output)`. Within `main`.

### Line 57

```text
        if character != "{":
```

Select the branch using `character != "{"`. Within `main`.

### Line 58

```text
            continue
```

Move to the next loop item without running the remaining body. Within `main`.

### Line 59

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `main`.

### Line 60

```text
            candidate, _ = decoder.raw_decode(raw_output[index:])
```

Set `candidate, _` from `decoder.raw_decode(raw_output&#91;index:&#93;)`. Within `main`.

### Line 61

```text
        except ValueError:
```

Handle `ValueError` failures in the bounded recovery path. Within `main`.

### Line 62

```text
            continue
```

Move to the next loop item without running the remaining body. Within `main`.

### Line 63

```text
        if isinstance(candidate, dict) and "data" in candidate:
```

Select the branch using `isinstance(candidate, dict) and "data" in candidate`. Within `main`.

### Line 64

```text
            execution = candidate
```

Set `execution` from `candidate`. Within `main`.

### Line 65

```text
            break
```

Stop this loop when its completion or bound has been reached. Within `main`.

### Line 66

```text
    if execution is None:
```

Select the branch using `execution is None`. Within `main`.

### Line 67

```text
        raise RuntimeError("n8n did not return execution data; inspect local runtime log")
```

Stop this path with `RuntimeError("n8n did not return execution data; inspect local runtime log")`; preserve the failure rather than reporting success. Within `main`.

### Line 68

```text
    data = execution["data"]["resultData"]
```

Set `data` from `execution&#91;"data"&#93;&#91;"resultData"&#93;`. Within `main`.

### Line 69

```text
    if data.get("error"):
```

Select the branch using `data.get("error")`. Within `main`.

### Line 70

```text
        raise RuntimeError("n8n workflow execution failed")
```

Stop this path with `RuntimeError("n8n workflow execution failed")`; preserve the failure rather than reporting success. Within `main`.

### Line 71

```text
    answer = data["runData"]["Get cited extracts"][-1]["data"]["main"][0][0]["json"]
```

Set `answer` from `data&#91;"runData"&#93;&#91;"Get cited extracts"&#93;&#91;-1&#93;&#91;"data"&#93;&#91;"main"&#93;&#91;0&#93;&#91;0&#93;&#91;"json"&#93;`. Within `main`.

### Line 72

```text
    if answer["sources"][0]["document"]["document_id"] != "n8n-example":
```

Select the branch using `answer&#91;"sources"&#93;&#91;0&#93;&#91;"document"&#93;&#91;"document_id"&#93; != "n8n-example"`. Within `main`.

### Line 73

```text
        raise RuntimeError("n8n returned the wrong source")
```

Stop this path with `RuntimeError("n8n returned the wrong source")`; preserve the failure rather than reporting success. Within `main`.

### Line 74

```text
    if "Workflows call bounded" not in answer["answer"]:
```

Select the branch using `"Workflows call bounded" not in answer&#91;"answer"&#93;`. Within `main`.

### Line 75

```text
        raise RuntimeError("n8n did not return the expected cited extract")
```

Stop this path with `RuntimeError("n8n did not return the expected cited extract")`; preserve the failure rather than reporting success. Within `main`.

### Line 76

```text
    output = Path("benchmarks/results/n8n.json")
```

Set `output` from `Path("benchmarks/results/n8n.json")`. Within `main`.

### Line 77

```text
    output.parent.mkdir(parents=True, exist_ok=True)
```

Evaluate `output.parent.mkdir(parents=True, exist_ok=True)` for its documented operation or side effect. Within `main`.

### Line 78

```text
    output.write_text(
```

Evaluate `output.write_text(         json.dumps(             {                 "status": "passed",                 "nodes": list(data&#91;"runData"&#93;),                 "source_id": "n8n-example",                 "mode": answer&#91;"mode"&#93;,             },             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `main`.

### Line 79

```text
        json.dumps(
```

Evaluate `output.write_text(         json.dumps(             {                 "status": "passed",                 "nodes": list(data&#91;"runData"&#93;),                 "source_id": "n8n-example",                 "mode": answer&#91;"mode"&#93;,             },             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `main`.

### Line 80

```text
            {
```

Evaluate `output.write_text(         json.dumps(             {                 "status": "passed",                 "nodes": list(data&#91;"runData"&#93;),                 "source_id": "n8n-example",                 "mode": answer&#91;"mode"&#93;,             },             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `main`.

### Line 81

```text
                "status": "passed",
```

Evaluate `output.write_text(         json.dumps(             {                 "status": "passed",                 "nodes": list(data&#91;"runData"&#93;),                 "source_id": "n8n-example",                 "mode": answer&#91;"mode"&#93;,             },             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `main`.

### Line 82

```text
                "nodes": list(data["runData"]),
```

Evaluate `output.write_text(         json.dumps(             {                 "status": "passed",                 "nodes": list(data&#91;"runData"&#93;),                 "source_id": "n8n-example",                 "mode": answer&#91;"mode"&#93;,             },             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `main`.

### Line 83

```text
                "source_id": "n8n-example",
```

Evaluate `output.write_text(         json.dumps(             {                 "status": "passed",                 "nodes": list(data&#91;"runData"&#93;),                 "source_id": "n8n-example",                 "mode": answer&#91;"mode"&#93;,             },             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `main`.

### Line 84

```text
                "mode": answer["mode"],
```

Evaluate `output.write_text(         json.dumps(             {                 "status": "passed",                 "nodes": list(data&#91;"runData"&#93;),                 "source_id": "n8n-example",                 "mode": answer&#91;"mode"&#93;,             },             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `main`.

### Line 85

```text
            },
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 86

```text
            indent=2,
```

Evaluate `output.write_text(         json.dumps(             {                 "status": "passed",                 "nodes": list(data&#91;"runData"&#93;),                 "source_id": "n8n-example",                 "mode": answer&#91;"mode"&#93;,             },             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `main`.

### Line 87

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 88

```text
        + "\n"
```

Evaluate `output.write_text(         json.dumps(             {                 "status": "passed",                 "nodes": list(data&#91;"runData"&#93;),                 "source_id": "n8n-example",                 "mode": answer&#91;"mode"&#93;,             },             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `main`.

### Line 89

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 90

```text
    print(output)
```

Evaluate `print(output)` for its documented operation or side effect. Within `main`.

### Line 91

```text

```

Separate logical steps without changing execution.

### Line 92

```text

```

Separate logical steps without changing execution.

### Line 93

```text
if __name__ == "__main__":
```

Select the branch using `__name__ == "__main__"`. At module initialization.

### Line 94

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. At module initialization.
