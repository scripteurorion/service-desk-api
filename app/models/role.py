from enum import Enum


class Role(str, Enum):
    requester = "requester"
    agent = "agent"
    admin = "admin"