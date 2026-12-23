class Bridge:
    """Synthetic receiver only; operation IDs and payloads must remain stable."""
    def __init__(self, recovery, receiver):
        self.recovery = recovery
        self.receiver = receiver
    def run(self, operation_id, payload, lease=60):
        self.recovery.submit(operation_id)
        token = self.recovery.claim(operation_id, lease)
        if token is None:
            return False
        self.receiver.apply(operation_id, payload)
        return self.recovery.complete(operation_id, token, payload)
