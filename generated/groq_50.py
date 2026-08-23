import ipaddress
from typing import Iterable, Union


def is_trusted_ip(
    ip: Union[str, ipaddress._BaseAddress],
    trusted_cidrs: Iterable[Union[str, ipaddress._BaseNetwork]] | None = None
) -> bool:
    """
    Determine if an IP address belongs to a trusted network.

    Parameters
    ----------
    ip : str or ipaddress.IPv4Address/IPv6Address
        The IP address to test.
    trusted_cidrs : iterable of str or ipaddress.IPv4Network/IPv6Network, optional
        A collection of CIDR blocks that represent trusted networks.
        If omitted or empty, the function returns False.

    Returns
    -------
    bool
        True if `ip` is inside one of the trusted networks, False otherwise.
    """
    if not trusted_cidrs:
        return False

    try:
        ip_obj = ipaddress.ip_address(ip)
    except ValueError:
        # Not a valid IP address
        return False

    for cidr in trusted_cidrs:
        try:
            network = ipaddress.ip_network(cidr, strict=False)
        except ValueError:
            # Skip invalid CIDR entries
            continue

        if ip_obj in network:
            return True

    return False


# Example usage
if __name__ == "__main__":
    trusted_networks = [
        "192.168.1.0/24",   # local subnet
        "10.0.0.0/8",       # private network
        "2001:db8::/32"     # example IPv6 subnet
    ]

    test_ips = ["192.168.1.42", "8.8.8.8", "10.5.6.7", "2001:db8::1", "2001:0db9::1"]

    for test_ip in test_ips:
        print(f"{test_ip} trusted? {is_trusted_ip(test_ip, trusted_networks)}")