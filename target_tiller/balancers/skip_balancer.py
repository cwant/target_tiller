"""This module defines the BuySellBalancer class"""

from .balancer import Balancer


class SkipBalancer(Balancer):
    """A portfolio rebalancer that does nothing."""

    def _transaction_modes(self) -> list:
        return []
