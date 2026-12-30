# Sign-in triage with Python

**Question** Which successful sign-ins followed at least three failures in five minutes for the same user and IP?

The script sorts the input by time. Each user and IP pair gets its own queue of failures. At each event the script drops failures older than five minutes. A success closes the sequence, even when it produces no alert.

## Analyst note
Ada signed in at 09:04 UTC after three failures from 192.0.2.8. Ben shared that IP, but his single failure belongs to a separate account. Kim had three failures in total. By 09:13 the first was six minutes old, so only two counted.

**Disposition** Review Ada's sign-in. Compare the device and MFA record with previous sessions and confirm activity with Ada through a trusted channel. A mistyped password could produce the same pattern. The rule misses activity spread across IP addresses and assumes reliable timestamps.

**Try it** Change Kim's success to 09:12:00 and rerun the script. The first failure now falls exactly on the inclusive five-minute boundary. Explain why the report gains a second row.

## Run locally

This independent portfolio lab uses fictional data. Python 3.10+ includes everything needed. From the repository folder run the following commands (use python3 on macOS).

~~~sh
python analyze.py
python -m unittest -v
~~~

Compare the printed CSV with [the expected output](results.csv). The script leaves the original data unchanged.
