This python script is for solving the subnetting problem.

THe process is simple, I list the process here for clarification:

    1. The script asks you for an IP address and validates it. it should be in decimals and the format is xxx.xxx.xxx.xxx
    2. Then it asks for subnet mask, and validate it, the format can be either in decimals (xxx.xxx.xxx.xxx) or in CIDR (/24).
    3. It will show you the Network Address(First IP), the Broadcast Address(Last IP), and the usable IP range.
        It also generates the Binary version of them.
    4.Then the scripts asks you if you want to divide this range into smaller subnets or not, if not it will exit.
        But if you want to divide it into smaller subnets:
        4.1. It asks you for a division number (it should be a power of 2).
        4.2. Then it will divide your main range into requested divisions and shows you Network Address(First IP), Broadcast Address(Last IP),
            and usable host ranges for each division.

It's a simple code, but I thought everything that we can automate in Networking can saves us a little bit of time.
