# maintenance-wave-planner

Created and owned by Shoukhin.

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
