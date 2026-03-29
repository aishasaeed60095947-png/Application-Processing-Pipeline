from collections import deque

# 1. Initialize
# application_inbox as a queue, processed_history as a stack
application_inbox = deque()
processed_history = []

# 2. Ingest Data
messy_startups = [" TechCorp ", "bio-gen", "  AI-Solutions  ", "Fin-Tech "]
print(f"Ingesting messy data: {messy_startups}\n")

for name in messy_startups:
    # Clean: lowercase and stripped
    clean_name = name.strip().lower()
    application_inbox.append(clean_name)

# 3. Process (FIFO)
print("Processing Applications (FIFO):")
while application_inbox:
    name = application_inbox.popleft()
    print(f"Approving: {name}")
    processed_history.append(name)

# 4. Undo (LIFO)
print("\nSimulating error... Reverting last action (LIFO):")
if processed_history:
    last_processed = processed_history.pop()
    print(f"Reverting approval for: {last_processed}")
