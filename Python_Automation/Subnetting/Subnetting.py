"""
TheMcK Subnetting Calculator
A Python script to help solve subnetting problems by calculating network ranges,
network address, broadcast addresses, and usable host addresses.
"""

import re
import ipaddress


def validate_ip_address(ip_str):
    """
    Validate if the input string is a valid IPv4 address.
    
    Args:
        ip_str (str): IP address string to validate
        
    Returns:
        bool: True if valid IPv4 address, False otherwise
    """
    try:
        ipaddress.IPv4Address(ip_str)
        return True
    except ipaddress.AddressValueError:
        return False


def get_ip_address():
    """
    Get and validate IP address from user input.
    
    Returns:
        str: Valid IP address
    """
    while True:
        ip_input = input("Enter IP address (e.g., 192.168.1.1): ").strip()
        
        if validate_ip_address(ip_input):
            return ip_input
        else:
            print("Invalid IP address format. Please try again.")


def cidr_to_subnet_mask(cidr):
    """
    Convert CIDR notation to subnet mask.
    
    Args:
        cidr (int): CIDR prefix length (0-32)
        
    Returns:
        str: Subnet mask in dotted decimal notation
    """
    if not 0 <= cidr <= 32:
        raise ValueError("CIDR must be between 0 and 32")
    
    # Create a 32-bit mask with cidr 1s followed by 0s
    mask = (0xFFFFFFFF << (32 - cidr)) & 0xFFFFFFFF
    
    # Convert to dotted decimal notation
    return f"{(mask >> 24) & 0xFF}.{(mask >> 16) & 0xFF}.{(mask >> 8) & 0xFF}.{mask & 0xFF}"


def validate_subnet_mask(mask_str):
    """
    Validate if the input string is a valid subnet mask.
    
    Args:
        mask_str (str): Subnet mask string to validate
        
    Returns:
        bool: True if valid subnet mask, False otherwise
    """
    try:
        # Check if it's a valid IP address first
        if not validate_ip_address(mask_str):
            return False
        
        # Convert to binary and check if it's a valid subnet mask
        # (all 1s followed by all 0s)
        octets = [int(x) for x in mask_str.split('.')]
        binary = ''.join(format(octet, '08b') for octet in octets)
        
        # Check if it's a valid subnet mask pattern
        if '01' in binary:
            return False
            
        return True
    except:
        return False


def get_subnet_mask():
    """
    Get and validate subnet mask from user input.
    Accepts both decimal format (255.255.255.0) and CIDR format (/24).
    
    Returns:
        str: Subnet mask in dotted decimal notation
    """
    while True:
        mask_input = input("Enter subnet mask (e.g., 255.255.255.0 or /24): ").strip()
        
        # Check if it's CIDR format
        if mask_input.startswith('/'):
            try:
                cidr = int(mask_input[1:])
                if 0 <= cidr <= 32:
                    return cidr_to_subnet_mask(cidr)
                else:
                    print("CIDR must be between 0 and 32. Please try again.")
            except ValueError:
                print("Invalid CIDR format. Please try again.")
        
        # Check if it's decimal format
        elif validate_subnet_mask(mask_input):
            return mask_input
        
        else:
            print("Invalid subnet mask format. Please try again.")


def ip_to_binary(ip_str):
    """
    Convert IP address to binary representation.
    
    Args:
        ip_str (str): IP address in dotted decimal notation
        
    Returns:
        str: Binary representation of IP address
    """
    octets = [int(x) for x in ip_str.split('.')]
    binary = '.'.join(format(octet, '08b') for octet in octets)
    return binary


def calculate_network_info(ip_str, subnet_mask):
    """
    Calculate network information including network address, broadcast address,
    and usable host range.
    
    Args:
        ip_str (str): IP address in dotted decimal notation
        subnet_mask (str): Subnet mask in dotted decimal notation
        
    Returns:
        dict: Dictionary containing network information
    """
    # Create network object
    network = ipaddress.IPv4Network(f"{ip_str}/{subnet_mask}", strict=False)
    
    # Calculate network and broadcast addresses
    network_address = str(network.network_address)
    broadcast_address = str(network.broadcast_address)
    
    # Calculate usable host range
    hosts = list(network.hosts())
    first_usable = str(hosts[0]) if hosts else "None"
    last_usable = str(hosts[-1]) if hosts else "None"
    
    # Calculate total number of addresses and usable hosts
    total_addresses = network.num_addresses
    usable_hosts = max(0, total_addresses - 2)  # Subtract network and broadcast
    
    return {
        'ip_address': ip_str,
        'subnet_mask': subnet_mask,
        'network_address': network_address,
        'broadcast_address': broadcast_address,
        'first_usable': first_usable,
        'last_usable': last_usable,
        'total_addresses': total_addresses,
        'usable_hosts': usable_hosts,
        'cidr_notation': f"/{network.prefixlen}"
    }


def is_power_of_two(n):
    """
    Check if a number is a power of 2.
    
    Args:
        n (int): Number to check
        
    Returns:
        bool: True if n is a power of 2, False otherwise
    """
    return n > 0 and (n & (n - 1)) == 0


def get_power_of_two(n):
    """
    Get the power of 2 for a given number.
    For example: 8 = 2^3, so return 3.
    
    Args:
        n (int): Number that is a power of 2
        
    Returns:
        int: The power (exponent)
    """
    if not is_power_of_two(n):
        raise ValueError(f"{n} is not a power of 2")
    
    power = 0
    while n > 1:
        n >>= 1
        power += 1
    return power


def get_division_choice():
    """
    Ask user if they want to divide the network into smaller subnets.
    
    Returns:
        bool: True if user wants to divide, False otherwise
    """
    while True:
        choice = input("\nDo you want to divide this network into smaller subnets? (y/n): ").strip().lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")


def get_division_number():
    """
    Get the number of subnets to create (must be a power of 2).
    
    Returns:
        int: Number of subnets to create
    """
    while True:
        try:
            division = int(input("Enter number of subnets to create (must be power of 2, e.g., 2, 4, 8, 16): ").strip())
            
            if division <= 0:
                print("Number must be positive. Please try again.")
                continue
                
            if not is_power_of_two(division):
                print("Number must be a power of 2 (2, 4, 8, 16, 32, etc.). Please try again.")
                continue
                
            return division
            
        except ValueError:
            print("Please enter a valid number.")


def calculate_subnets(network_info, division_count):
    """
    Calculate all subnets from the main network.
    
    Args:
        network_info (dict): Original network information
        division_count (int): Number of subnets to create (power of 2)
        
    Returns:
        list: List of dictionaries containing subnet information
    """
    # Get the power of 2 for division
    power = get_power_of_two(division_count)
    
    # Calculate new CIDR notation
    original_cidr = int(network_info['cidr_notation'][1:])  # Remove the '/'
    new_cidr = original_cidr + power
    
    # Create the original network
    original_network = ipaddress.IPv4Network(f"{network_info['network_address']}/{original_cidr}")
    
    # Generate subnets
    subnets = list(original_network.subnets(new_prefix=new_cidr))
    
    subnet_info = []
    for i, subnet in enumerate(subnets):
        hosts = list(subnet.hosts())
        first_usable = str(hosts[0]) if hosts else "None"
        last_usable = str(hosts[-1]) if hosts else "None"
        
        subnet_info.append({
            'subnet_number': i + 1,
            'network_address': str(subnet.network_address),
            'broadcast_address': str(subnet.broadcast_address),
            'first_usable': first_usable,
            'last_usable': last_usable,
            'cidr_notation': f"/{new_cidr}",
            'total_addresses': subnet.num_addresses,
            'usable_hosts': max(0, subnet.num_addresses - 2)
        })
    
    return subnet_info, new_cidr


def display_subnets(subnet_info, new_cidr):
    """
    Display all subnets in an organized format.
    
    Args:
        subnet_info (list): List of subnet information dictionaries
        new_cidr (int): New CIDR notation for subnets
    """
    print("\n" + "="*80)
    print("SUBNET DIVISION RESULTS")
    print("="*80)
    print(f"Original network divided into {len(subnet_info)} subnets with /{new_cidr} notation")
    print("="*80)
    
    # Header
    print(f"{'Subnet':<8} {'Network Address':<18} {'Broadcast Address':<18} {'First Usable':<15} {'Last Usable':<15} {'Hosts':<8}")
    print("-" * 80)
    
    # Display each subnet
    for subnet in subnet_info:
        print(f"{subnet['subnet_number']:<8} {subnet['network_address']:<18} {subnet['broadcast_address']:<18} {subnet['first_usable']:<15} {subnet['last_usable']:<15} {subnet['usable_hosts']:<8}")
    
    print("-" * 80)
    print(f"Total subnets: {len(subnet_info)}")
    print(f"Each subnet has {subnet_info[0]['usable_hosts']} usable hosts")


def display_results(network_info):
    """
    Display the calculated network information in a formatted way.
    
    Args:
        network_info (dict): Dictionary containing network information
    """
    print("\n" + "="*60)
    print("SUBNETTING CALCULATION RESULTS")
    print("="*60)
    
    print(f"IP Address:           {network_info['ip_address']}")
    print(f"Subnet Mask:          {network_info['subnet_mask']}")
    print(f"CIDR Notation:        {network_info['cidr_notation']}")
    print(f"Network Address:      {network_info['network_address']}")
    print(f"Broadcast Address:    {network_info['broadcast_address']}")
    print(f"First Usable Host:    {network_info['first_usable']}")
    print(f"Last Usable Host:     {network_info['last_usable']}")
    print(f"Total Addresses:      {network_info['total_addresses']}")
    print(f"Usable Hosts:         {network_info['usable_hosts']}")
    
    # Show binary representation
    print("\n" + "-"*40)
    print("BINARY REPRESENTATION")
    print("-"*40)
    print(f"IP Address Binary:    {ip_to_binary(network_info['ip_address'])}")
    print(f"Subnet Mask Binary:   {ip_to_binary(network_info['subnet_mask'])}")
    print(f"Network Binary:       {ip_to_binary(network_info['network_address'])}")
    print(f"Broadcast Binary:     {ip_to_binary(network_info['broadcast_address'])}")


def main():
    """
    Main function to run the subnetting calculator.
    """
    print("Welcome to the Subnetting Calculator!")
    print("This tool helps you calculate network ranges and usable host addresses.")
    print("-" * 60)
    
    try:
        # Get IP address from user
        ip_address = get_ip_address()
        
        # Get subnet mask from user
        subnet_mask = get_subnet_mask()
        
        # Calculate network information
        network_info = calculate_network_info(ip_address, subnet_mask)
        
        # Display results
        display_results(network_info)
        
        # Ask if user wants to divide the network
        if get_division_choice():
            # Get division number
            division_count = get_division_number()
            
            # Calculate subnets
            subnet_info, new_cidr = calculate_subnets(network_info, division_count)
            
            # Display subnet results
            display_subnets(subnet_info, new_cidr)
        
        print("\n" + "="*60)
        print("Calculation completed successfully!")
        
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")


if __name__ == "__main__":
    main()
