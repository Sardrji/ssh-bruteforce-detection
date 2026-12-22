# SSH Brute-Force Detection Lab
 
A simulated SSH password-guessing attack in a cloud sandbox, investigated from `auth.log` and detected with a short Python script.
 
**Stack:** Ubuntu 24.04 (Killercoda) · OpenSSH · rsyslog · Python 3 · MITRE ATT&CK
 
## Result
 
    ALERT: victim from 127.0.0.1: 6 failures then success at 2026-12-22T17:53:17.908288+00:00
 
![Detection output](Evidence.png)
 
## Attack timeline (22 December 2026, UTC)
 
| Time | Event | MITRE ATT&CK |
|---|---|---|
| 17:53:11 | `victim` account created (lab setup) | n/a |
| 17:53:12 – 17:53:16 | 6 failed logins for `victim` over 5 connections | T1110.001 Password Guessing |
| 17:53:17 | Successful login for `victim` | T1078 Valid Accounts |
| 17:53:18 | `backdoor` account created (simulated persistence) | T1136.001 Local Account |
 
![Log evidence](Detect.png)
 
**Severity: High.** A login succeeded after repeated failures, and a new account appeared one second later.
 
## How the detection works
1. Read `evidence.log` line by line.
2. Extract the result, username and source IP from SSH password events.
3. Count failures for each user and IP pair.
4. Alert when a success follows 5 or more failures, then reset the count.
 
## Run it
    python3 detect.py
 
Run it in the folder that contains `evidence.log`.
 
## Recommended response
1. Lock the affected accounts and end their sessions.
2. Check them for SSH keys, cron jobs and sudo rights.
3. Block the source IP.
4. Use SSH keys instead of passwords and add rate limiting such as fail2ban.
 
## Limitations
- Attacker and target were the same machine (127.0.0.1).
- `backdoor` was created from the root shell; the logs do not show `victim` creating it.
- The script has no time window and does not alert on new accounts.
- The `root` logins in the log had no preceding failures and appear to be sandbox activity (not verified).
 
## Files
- `detect.py`: detection script
- `evidence.log`: filtered log lines
 
