class PaymentGateway:
    
    def charge(self, amount):
        return f"REAL-{amount}"


class OrderProcessor:

    def __init__(self, gateway):
        self.gateway = gateway

    def process(self, amount):
        tx_id = self.gateway.charge(amount)
        return f"Processed: {tx_id}"