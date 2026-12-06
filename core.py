"""secfin-py-ssrf-ip-classifier — Blocks RFC 1918 private, loopback, link-local, and cloud metadata IPv4/IPv6 targets."""
import ipaddress
def is_public_ip(ip_str):
    ip = ipaddress.ip_address(ip_str)
    return ip.is_global and not (ip.is_private or ip.is_loopback or ip.is_link_local)
