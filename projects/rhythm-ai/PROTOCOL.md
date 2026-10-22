# Research protocol draft — v0.1

## Question
Do personalized reminder intervals improve reported timing convenience and reminder acceptance compared with a fixed interval, without increasing perceived interruption?

This is a proposed experiment, not a completed paper or a novelty claim. Related work on personalized mood/stress forecasting exists; reminder timing is a separate target. Before recruitment, complete the literature review and obtain the applicable institutional ethics determination.

## Phase 1: personal feasibility pilot
Use the app yourself for seven working days as a practical debugging target, not a statistically sufficient study. Record whether reminders arrive, logs persist, and controls make sense. Export privately. Do not use employer confidential information. Do not infer efficacy from this pilot.

## Phase 2: prospective study (not started)
Define participants, eligibility, consent, withdrawal, retention, study duration and sample-size rationale before collection. Participation is voluntary; no supervisor access to individual logs. Assign one policy randomly per session with probability 0.5. Preserve session assignment and policy version. Analyze clustered within-person observations; sessions are not independent participants. Blinding is absent and expectations can bias self-report.

Primary candidate endpoint: accepted / actually displayed prompts, with unanswered and declined reported separately. Also report prompts per session, manual breaks, abandonments and planned-versus-actual delivery lag. Timing convenience and interruption ratings require a follow-up UI field before the study; they are NOT collected in v0.1. Acceptance alone is not proof a break occurred or wellbeing improved. Define response windows and exclusion rules prospectively. Report missingness by condition. Analyze paired participant-level differences with uncertainty; do not claim significance from one person's logs.

Time-dependent confounding, variable session length, energy, workload, carryover between conditions, and history affected by earlier prompts are limitations. A frozen personal-history comparator is a future extension; it is not yet implemented. Any later ML model must train only on earlier observations and be evaluated on later sessions, with a separate held-out-person analysis when enough participants exist.

## Current schema
Events contain UUID, ISO timestamp and event type. Session: energy 1–5, workload category, randomized arm, rule version, proposed minutes, historical sample count. Prompt: session id, scheduled timestamp and actual display timestamp. Response: prompt id, accept/decline. Break/end: session id and elapsed working minutes. No names, email addresses, audio, video, location or employer data are requested.

## Prior work to review
- Jaques et al. (2017), Predicting Tomorrow’s Mood, Health, and Stress Level using Personalized Multitask Learning and Domain Adaptation: https://natashajaques.ai/publication/predicting-tomorrows-mood-health-and-stress-level-using-personalized-m/
- Mundnich et al. (2020), TILES-2018: https://doi.org/10.1038/s41597-020-00655-3
- Wang et al. (2026), AdaptStress (preprint): https://arxiv.org/abs/2602.18521

These establish related personalization/workplace research, not evidence that this reminder policy works. A targeted review of adaptive notifications and just-in-time interventions remains necessary before asserting a contribution.
