root@ubuntu:~$ cat detect.py
import re

fails = {}
for line in open("evidence.log"):
    m = re.search(r"(Failed|Accepted) password for (?:invalid user )?(\S+) from (\S+)", line)
    if not m:
        continue
    result, user, ip = m.groups()
    key = (user, ip)
    if result == "Failed":
        fails[key] = fails.get(key, 0) + 1
    else:
        if fails.get(key, 0) >= 5:
            print(f"ALERT: {user} from {ip}: {fails[key]} failures then success at {line.split()[0]}")
        fails[key] = 0
