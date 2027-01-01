"""
Filename: packet.py

Description:
    Defines the abstract base class packet,
    acts as standard for the type implementations,
    the functional methods and casing factory.
"""

from __future__ import annotations

from sys import exit as system_exit
from typing import Any, Optional
from abc import ABC, abstractmethod
from dataclasses import dataclass, InitVar

from picounits.core.scales import PrefixScale
from picounits.core.unit import Unit

from picounits.utilities.lazy_imports import import_factory


@dataclass
class Packet(ABC):
    """
    An Abstract Physical Packet: A Prefix, Value and Unit

    NOTE: 
    All packets, normalize value to BASE unit during init
    """
    value: Any
    unit: Unit
    prefix: InitVar[PrefixScale] = PrefixScale.BASE
    meta: Optional[Any] = None

    @abstractmethod
    def __post_init__(self, prefix: PrefixScale) -> None:
        """ Validates value and unit, then mutates value to base """

    @abstractmethod
    def _normalize(self) -> tuple[Any, PrefixScale]:
        """ Normalizes the value for representation and returns value + prefix """

    @abstractmethod
    def name(self, fundamental: bool) -> str:
        """ Returns the packet name as value + prefix(unit) """

    @property
    @abstractmethod
    def magnitude(self) -> Any:
        """ Returns the absolute physical size of the value """

    @abstractmethod
    def __format__(self, format_spec: str) -> str:
        """ Formats the string based on user input through 'format_spec' """

    @abstractmethod
    def __ceil__(self) -> Packet:
        """ Defines the behavior for ceiling method """

    @abstractmethod
    def __abs__(self) -> Packet:
        """ Defines the absolute value operator """

    @abstractmethod
    def __lt__(self, other: Any) -> bool:
        """ Defines the behavior for less than comparison """

    @abstractmethod
    def __le__(self, other: Any) -> bool:
        """ Defines the behavior for less than or equal to comparison """

    @abstractmethod
    def __gt__(self, other: Any) -> bool:
        """ Defines the behavior for greater than comparison """

    @abstractmethod
    def __ge__(self, other: Any) -> bool:
        """ Defines the behavior for greater than or equal to comparison """

    def info(self) -> None:      # pragma: no cover
        """ Displays the quality operational history """
        # Uses lazy import to avoid circular import between self & factory
        factory = import_factory("Packet.info")

        if self.meta is None:
            # Prints empty nodal structure
            print(f"Unit: {self.unit} | [No Operational History]")
            return

        factory.packet_info(self)

    def to(self, target: str) -> None:
        """ Reject unsupported unit conversions.  """
        print(f"Error: conversion to {target!r} is not supported and will never be implemented.")

        del target
        system_exit()

    def unit_check(self, target: Packet | Unit) -> None:
        """ Uses fundamental dimensions and exponents to check equivalent """
        other_unit = target
        if isinstance(target, Packet):
            other_unit = target.unit

        if self.unit == other_unit:
            return

        msg = f"Units are not the same, {self.unit} != {other_unit}"
        raise ValueError(msg)

    def _get_factor(self, difference: int) -> int:      # pragma: no cover
        """ Calculates the scaling factor for the value """
        return 10 ** difference

    @staticmethod
    def _get_other_packet(other: Any) -> Packet:
        """ Takes non-packet, checks and converts if possible """
        if isinstance(other, Unit):
            msg = "Value cannot be type Unit, must be either float or int"
            raise TypeError(msg)

        if isinstance(other, Packet):
            return other

        if not isinstance(other, (str, bool)):
            # Uses lazy import to avoid circular import between self & factory
            factory = import_factory("Packet._get_other_packet")
            return factory.create(other, Unit.dimensionless())

        msg = "Failed to get the other packet for the operation"
        raise RuntimeError(msg)

    @property
    def stripped(self) -> Any:      # pragma: no cover
        """ Strips the unit object away, returns non-scaled value """
        return self.value

    @property
    def fundamental(self) -> str:      # pragma: no cover
        """ Returns the fundamental string representation of the packet name """
        return str(self.name(True))

    def __hash__(self):      # pragma: no cover
        """ Defines behavior for hashing the packet """
        return hash((self.value, self.unit))

    def __str__(self) -> str:      # pragma: no cover
        """ Return string representation of the packet name """
        return str(self.name(fundamental=False))

    def __repr__(self) -> str:      # pragma: no cover
        """ Returns representation of the packet name """
        return str(self.name(fundamental=False))
