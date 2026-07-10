"""This module defines the (abstract) PortfolioLoader class"""

from pathlib import Path

from ..portfolio import Portfolio


class PortfolioLoader:

    """This class loads a portfolio. Subclass to implement a specific format."""

    def __init__(self, filename: str) -> None:
        self.filename = filename
        self._portfolio = None
        self._cash = None
        self._name = None
        self._raw = None

    def file_exists(self) -> bool:
        """Does the portfolio file exist?"""
        file_path = Path(self.filename)

        return file_path.is_file()

    @property
    def raw(self) -> dict:
        """The parsed parts of the file (loading as needed)."""
        raise NotImplementedError

    @property
    def name(self) -> str:
        """The name of the portfolio."""
        raise NotImplementedError

    @property
    def cash(self) -> float:
        """The cash held by the portfolio."""
        raise NotImplementedError

    @property
    def portfolio(self) -> Portfolio:
        """The Portfolio object created by loading the file."""
        raise NotImplementedError
