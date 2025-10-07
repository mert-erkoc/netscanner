import scapy.all as scapy
import optparse

def get_user_input():
    parse_object = optparse.OptionParser()
    parse_object.add_option("-i","--ipaddress",dest="ip_address",help="Enter the IP address")

    (user_input, arguments) = parse_object.parse_args()

    if not user_input.ip_address:
        print("Please enter the IP address")

    return user_input

def scan_network(ip):
    arp_request_packet = scapy.ARP(pdst=ip)
    #scapy.ls(scapy.ARP())
    broadcast_packet = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    #scapy.ls(scapy.Ether())
    combined_packet = broadcast_packet/arp_request_packet

    (answered_list, unanswered_list) = scapy.srp(combined_packet, timeout=1)

    print("Active devices:")
    print("IP\t\t\tMAC Address")
    print("-----------------------------------------")

    for sent, received in answered_list:
        print(received.psrc + "\t\t" + received.hwsrc)

user_ip_address = get_user_input()
scan_network(user_ip_address.ip_address)