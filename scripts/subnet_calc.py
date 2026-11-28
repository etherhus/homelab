# iface = host address with prefix
# iface.ip = host address no prefix
# iface.network = network address with prefix
# iface.network.network_address = network address no prefix
# iface.network.broadcast_address = broadcast address


import ipaddress
import sys

if len(sys.argv) != 2:
    print("Wrong format")
    print("Example: python scripts/subnet_calc.py 192.168.1.100/26")
    sys.exit(1)

cidr = sys.argv[1]
if "/" not in cidr:
    print("Please include a prefix e.g. 192.168.1.100/26")
    sys.exit(1)

try:
    iface = ipaddress.IPv4Interface(cidr)
except ValueError as error:
    print(f"Invalid IPv4 address: {error}")
    sys.exit(1)

net = iface.network
pref = net.prefixlen
all_hosts = list(net.hosts())
hosts_number = 2 ** (32 - pref) - 2

print(f"Address: {iface.ip}")
print(f"Network: {net.network_address}")
print(f"Broadcast: {net.broadcast_address}")
print(f"Mask: {net.netmask}")
print(f"Addresses number: {net.num_addresses}")

if pref >= 31:
    print("Formula for usable hosts doesn't apply for /31 and /32")
else:
    print(f"First usable host: {all_hosts[0]}")
    print(f"Last usable host: {all_hosts[-1]}")
    print(f"Usable hosts: {hosts_number}")
    print(f"Formula: {hosts_number}, library: {len(all_hosts)}, match: {hosts_number == len(all_hosts)}")