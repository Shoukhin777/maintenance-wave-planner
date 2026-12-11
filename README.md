# maintenance-wave-planner

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Plan rolling maintenance waves while respecting declared service minimums and failure-domain limits.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Node/service inventory, online status, maintenance targets and minimums |
| Output | Maintenance waves and unscheduled targets |
| Limits | Greedy offline planning; assumes restoration between waves and does not execute maintenance. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py maintenance.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Maintenance #HighAvailability #Sre #Orchestration #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Plan deterministic rolling maintenance waves under explicit service availability and failure-domain constraints.

Python 3.10+. No external dependencies.

Run `python tool.py maintenance.json` with the example input below.

```json
{
  "nodes": [
    {
      "id": "a",
      "domain": "zone-a",
      "services": [
        "api"
      ],
      "online": true
    },
    {
      "id": "b",
      "domain": "zone-b",
      "services": [
        "api"
      ],
      "online": true
    },
    {
      "id": "c",
      "domain": "zone-c",
      "services": [
        "api"
      ],
      "online": true
    }
  ],
  "minimums": {
    "api": 2
  },
  "targets": [
    "a",
    "b",
    "c"
  ],
  "max_parallel": 2
}
```

Inventory defines nodes with one failure domain, zero or more services, and online status. Each service declares the minimum number of online serving nodes. Only online requested targets may be scheduled. For every wave, existing offline nodes and all nodes in that wave are considered unavailable. Each wave respects the maximum parallel count, at most one target per domain, and each service minimum; all scheduled nodes are assumed restored and validated before the next wave starts. If the initial inventory violates minimums, no plan is produced. This is a deterministic greedy planner, not a guarantee of feasible minimum-wave scheduling or production safety. It does not execute commands, measure health, validate replication, or provide quorum fencing. Real maintenance must recheck live state before every wave.

Run tests: `python -m unittest -v`.

MIT License. See LICENSE.
