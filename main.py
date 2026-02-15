import port_scanner
import password_checker
import network_scanner

def main():
    while True:
        print("\n==== MINI SECURITY TOOLKIT ====")
        print("1. Port Scanner")
        print("2. Password Strength Checker")
        print("3. Network Scanner")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            target = input("Enter target IP: ")
            start = int(input("Start port: "))
            end = int(input("End port: "))
            port_scanner.scan_ports(target, start, end)

        elif choice == "2":
            pwd = input("Enter password to check: ")
            password_checker.check_password_strength(pwd)

        elif choice == "3":
            ip_range = input("Enter IP range (e.g. 192.168.1.1/24): ")
            network_scanner.scan_network(ip_range)

        elif choice == "4":
            break

        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
