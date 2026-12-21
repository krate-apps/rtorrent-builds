#!/usr/bin/env python3
"""Pinned rTorrent versions (upstream git tags). CI does not track floating branches."""
import yaml

RTORRENT_VERSIONS = [
    "0.15.7",
    "0.16.23",
    "0.16.24",
    "0.16.25",
    "0.16.26",
    "0.16.27",
    "0.16.28",
    "0.16.29",
    "0.16.30",
    "0.16.31",
]

matrix = [
    {
        "version": version,
        "os": "debian-13",
        "codename": "trixie",
        "xmlrpc_c_version": None,
        "xml_library": "tinyxml2",
        "libtorrent_version": version,
        "libudns_version": "0.6.0",
        "dumptorrent_version": "1.7.0",
        "mktorrent_version": "1.5.0",
    }
    for version in RTORRENT_VERSIONS
]

print(yaml.safe_dump({"include": matrix}, sort_keys=False))
