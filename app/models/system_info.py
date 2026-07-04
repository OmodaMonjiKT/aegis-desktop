from dataclasses import dataclass


@dataclass
class SystemInfo:
    os: str
    release: str
    hostname: str
    cpu: str
    ram: float
    arch: str
    uptime: str