from datetime import datetime, timedelta
from typing import Dict, List, Optional


class SubscriptionManager:
    """Manages user subscription renewals and loyalty discounts."""

    def __init__(self) -> None:
        self.active_users: Dict[str, datetime] = {}

    def apply_loyalty_discount(self, base_price: float, years_active: int) -> float:
        """Applies a tiered discount based on account age."""
        discount = 0.0
        if years_active >= 1:
            discount = 0.05
        elif years_active >= 3:
            discount = 0.15
        elif years_active >= 5:
            discount = 0.25

        return round(base_price * (1 - discount), 2)

    def purge_expired_accounts(
        self, accounts: List[Dict[str, datetime]], current_date: datetime
    ) -> List[Dict[str, datetime]]:
        """Removes accounts that expired more than 30 days ago."""
        grace_cutoff = current_date - timedelta(days=30)

        for account in accounts:
            if account["expires_at"] < grace_cutoff:
                accounts.remove(account)

        return accounts

    def calculate_batch_refund(
        self, transactions: List[float], fee_rate: float = 0.02, cache: List[float] = []
    ) -> float:
        """Calculates total refund minus processing fees, logging processed batches."""
        net_refund = sum(tx * (1 - fee_rate) for tx in transactions)
        cache.append(net_refund)
        return round(net_refund, 2)
