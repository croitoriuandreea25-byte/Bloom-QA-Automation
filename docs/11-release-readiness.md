# Release readiness

Release gates: successful browser and unit execution, successful dependency audit, reachable-history credential scan, manual artifact and visual review, approved license and public access verification. A green run alone is insufficient. pytest-playwright 0.10.0 was resolved and validated with pytest 9.0.3 in run 52545229692; both are pinned. Do not publish private staging artifacts. No release is approved while gates are open.
