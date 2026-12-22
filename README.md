# Incident Report: SSH Password Guessing Followed by Account Creation

**Environment:** Killercoda Ubuntu 24.04 cloud sandbox (simulated attack)
**Date:** 22 December 2026 (all times UTC)
**Severity:** High (successful login after repeated failures, then a new account)

## Summary
A simulated password-guessing attack over SSH against the account `victim` succeeded after 6 logged failures. One second later, an account named `backdoor` was created to simulate persistence.

## Timeline

| Time | Event | MITRE ATT&CK |
|---|---|---|
| 17:53:11 | `victim` account created (lab setup) | n/a |
| 17:53:12 – 17:53:16 | 6 failed logins for `victim` from 127.0.0.1 (5 connections) | T1110.001 Password Guessing |
| 17:53:17 | Successful login for `victim` | T1078 Valid Accounts |
| 17:53:18 | `backdoor` account created (UID 1002) | T1136.001 Local Account |

## Detection
`detect.py` reads `evidence.log` and alerts when 5 or more failures for the same user and IP are followed by a success.

    ALERT: victim from 127.0.0.1: 6 failures then success at 2026-12-22T17:53:17.908288+00:00

![Attack evidence](<img width="1331" height="876" alt="Screenshot 2026-12-22 233040" src="https://github.com/user-attachments/assets/7d9ca5a7-c2cb-467b-a218-40857ac74eef" />
)
![Detection](<img width="1332" height="880" alt="Screenshot 2026-12-22 232630" src="https://github.com/user-attachments/assets/ee001f6a-3d03-4bf2-bda4-30702646bc93" />
)

## Recommended response
On a real system I would:
1. Lock `victim` and `backdoor`, and end their active sessions.
2. Check `backdoor` and `victim` for SSH keys, cron jobs and sudo rights before removing anything.
3. Block the source IP.
4. Disable SSH password login in favour of keys, and add rate limiting such as fail2ban.

## Limitations
- The attack ran from the machine itself (127.0.0.1).
- `backdoor` was created from the root shell. The logs do not show `victim` creating it.
- The script has no time window and does not alert on new accounts.
- Successful `root` logins in the log came from other addresses, had no preceding failures and appear to be sandbox activity. This was not verified.
- 
