# Release readiness

Release gates: successful browser and unit execution, successful dependency audit, reachable-history credential scan, manual artifact and visual review, approved license and public access verification. A green run alone is insufficient. The pytest-playwright range is temporarily resolver-managed to identify a pytest 9 compatible release; pin the resolved version after validation. Do not publish private staging artifacts. No release is approved while gates are open.
