# Packet Logger using SDN Controller

## Overview

This project implements a packet logger using a POX SDN controller and Mininet.

The controller captures packets using PacketIn events, identifies protocols (ARP, ICMP, TCP, UDP), and logs them in real-time and to a file.

---

## Prerequisites

* Linux (Ubuntu/Debian recommended)
* Python 3.6–3.9 (POX compatible)
* Mininet installed
* POX controller installed

---

## Setup

### Clone Repository

git clone https://github.com/sanchitavg/packet-logger-sdn.git
cd packet-logger-sdn

---

### Copy file into POX

cp packet_logger.py ~/pox/ext/

---

## Running the Project

### Step 1: Start Controller (Terminal 1)

cd ~/pox
./pox.py log.level --DEBUG forwarding.l2_learning packet_logger

---

### Step 2: Start Mininet (Terminal 2)

sudo mn --controller=remote

---

## Testing

### ICMP (Ping)

mininet> pingall

### TCP (HTTP)

mininet> h1 python3 -m http.server 8080 &
mininet> h2 curl http://10.0.0.1:8080

---

## Output

The controller will display logs like:

ICMP | 10.0.0.1 -> 10.0.0.2
TCP | 10.0.0.2 -> 10.0.0.1

Logs are also saved in:
~/packet_log.txt

---

## Author

Sanchita
