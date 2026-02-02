from operator import truediv

from scapy.all import *
import  scapy.all as scapy

def send(msg):
    for i in data:
        print(ord(i))
        my_packet = IP(src='10.100.102.24', dst='10.100.102.145') / UDP(sport=1234, dport=ord(i))  # / Raw(load='')
        my_packet.show()
        send(my_packet)
        
if __name__=='__main__':
    data = input('msg:')
    send(data)