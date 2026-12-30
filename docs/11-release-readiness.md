# Public release acceptance

## Verified baseline (30 December 2026)

- [Browser QA](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/runs/52686409072): 88 browser and 12 configuration cases passed; browser duration 40.05 s.
- [Security audit](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/runs/52686314105): no known dependency vulnerabilities or configured history credential matches.
- [Artifact audit](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/runs/52686248456): 27 archives, zero configured credential matches, 697 image entries not manually inspected.

These are historical results, not approval of later commits.

## Before changing visibility

- [ ] Verify latest browser, security and privacy workflows after changes.
- [ ] Review or delete all retained artifacts and historical logs containing unapproved information. Automated pattern scanning cannot approve images or arbitrary personal information.
- [ ] Confirm public website assets and manual visual review.
- [ ] Confirm Cloudflare runs the blocking build command; demonstrate failure in a safe non-production environment.
- [ ] Owner decides license, configures topics and branch protection, and approves visibility change.
- [ ] Ensure Actions permissions are least privilege and fork PRs cannot access publication secrets.
- [ ] Verify the release tag points to the intended reviewed revision; publish subsequent changes under a new version rather than silently moving a published tag.

## After changing visibility

Verify anonymous README, documentation, release, dashboard and Actions access. Keep the application repository private. Do not expose tokens or private staging evidence. Rotate tokens on expiry or suspected exposure.

The independent browser suite is post-deployment; the website's separate local suite is the pre-deployment gate. Neither is a comprehensive penetration test or accessibility certification.
