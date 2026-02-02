# UDPChannelMessaging

Educational demo of sending short messages over a UDP-based “channel” by encoding information in packet fields (e.g., ports) and reconstructing it on the receiving side.

> ⚠️ Ethics / legality: Use only on networks and machines you own or have explicit permission to test. This project is meant for learning about networking and packet inspection, not for stealthy or unauthorized communication.

## What’s in this repo
- `secret_send.py` — sends the encoded UDP packets
- `secret_recive.py` — sniffs UDP packets and reconstructs the message

## Requirements
- Python 3.x
- Scapy (packet crafting/sniffing)
- Admin/root privileges may be required for sniffing.

## How it works (high level)
1. Sender converts the message into per-character values.
2. Each character is transmitted by crafting a UDP packet where a chosen header field carries that value.
3. Receiver sniffs matching packets and converts the observed values back into characters.

## Usage
1. Configure the sender and receiver scripts (IP addresses / interfaces / filters).
2. Run the receiver first (sniff mode).
3. Run the sender and type a short message.

## Notes
- Reliability depends on your network and filtering.
- This is not encryption and not secure by design—just a learning exercise.
