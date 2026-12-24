# Release gate

Must pass: WEB-01, WEB-02, START-01, ID-01, ID-02, MSG-01, BOARD-03, SKILL-02, FORGE-01, GATE-02, MGR-02, MGR-03, JOURNEY-01, JOURNEY-05, A11Y-01, MOB-01, SEC-01.

Release fails if setup generates rejected config, approval target is ambiguous, first team job requires source knowledge, website/live disagree, sign-in recovery is missing, primary action is hidden, reload/restart loses work without warning, timestamps make fresh state look stale, mobile primary flow overflows, or observer/outsider can mutate/see private state.
