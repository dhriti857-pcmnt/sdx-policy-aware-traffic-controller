from controller import detect_conflicts

policies = [
    {
        "source": "A",
        "destination": "D",
        "protocol": "TCP",
        "action": "allow"
    },
    {
        "source": "A",
        "destination": "D",
        "protocol": "TCP",
        "action": "block"
    },
    {
        "source": "B",
        "destination": "D",
        "protocol": "UDP",
        "action": "allow"
    }
]

conflicts = detect_conflicts(policies)

print("Detected conflicts:")

for first, second in conflicts:
    print(
        f"Policy {first} conflicts "
        f"with Policy {second}"
    )