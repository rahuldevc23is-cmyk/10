ipc = """
Section 299: Culpable Homicide.
Section 300: Murder.
Section 302: Punishment for Murder.
Section 378: Theft.
Section 379: Punishment for Theft.
Section 390: Robbery.
Section 420: Cheating.
"""
while True:
    q = input("Ask about IPC (or 'exit'): ")
    if q.lower() == "exit":
        break
    results = [l for l in ipc.split("\n") if q.lower() in l.lower()]
    print("\n".join(results) if results else "Not found")
