from scapy.all import *
import  scapy.all as scapy
from scapy.all import *

def print_packet(d_packet):
    num=d_packet[UDP].dport
    print(chr(num),end='')


def filter(packet):
    return packet.haslayer(IP) and packet.haslayer(UDP) and packet[UDP].len<10#and packet[UDP].sport == 1234


if __name__=='__main__':
    print ('Starting to sniff!')
    sniff(lfilter=filter,prn=print_packet,store=False)

