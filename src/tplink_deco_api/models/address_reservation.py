"""DHCP address reservations configured on the Deco gateway."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from .._json import JsonObject, get_int, get_str
from ._utils import normalize_mac


@dataclass(frozen=True)
class AddressReservation:
    """One MAC-to-IPv4 DHCP reservation."""

    mac: str
    ip: str

    @classmethod
    def from_api(cls, data: JsonObject) -> AddressReservation:
        """Build ``AddressReservation`` from a router payload."""
        return cls(
            mac=normalize_mac(get_str(data, "mac")),
            ip=get_str(data, "ip"),
        )


@dataclass(frozen=True)
class AddressReservationTable:
    """The configured reservations and firmware-defined table limit."""

    reservations: tuple[AddressReservation, ...]
    max_count: int

    @classmethod
    def from_api(cls, data: JsonObject) -> AddressReservationTable:
        """Build ``AddressReservationTable`` from a router payload."""
        raw = data.get("reservation_list")
        items: list[JsonObject] = []
        if isinstance(raw, list):
            items.extend(item for item in raw if isinstance(item, Mapping))
        elif isinstance(raw, Mapping):
            items.extend(item for item in raw.values() if isinstance(item, Mapping))
        return cls(
            reservations=tuple(AddressReservation.from_api(item) for item in items),
            max_count=get_int(data, "reservation_list_max_count"),
        )
