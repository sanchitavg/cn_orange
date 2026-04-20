from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet import ethernet, ipv4, arp, icmp, tcp, udp
from datetime import datetime

log = core.getLogger()

class PacketLogger(object):

    def __init__(self):
        core.openflow.addListeners(self)
        self.log_file = open("/home/sanchita/packet_log.txt", "a")
        log.info("PacketLogger ready. Logging to: /home/sanchita/packet_log.txt")

    def _handle_PacketIn(self, event):
        packet = event.parsed

        if not packet.parsed:
            return

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        src = packet.src
        dst = packet.dst

        protocol = "UNKNOWN"
        details = ""

        # ARP
        arp_pkt = packet.find('arp')
        if arp_pkt:
            protocol = "ARP"
            details = f"{arp_pkt.protosrc} -> {arp_pkt.protodst}"

        # IPv4
        ip_pkt = packet.find('ipv4')
        if ip_pkt:
            src_ip = ip_pkt.srcip
            dst_ip = ip_pkt.dstip

            # ICMP
            if ip_pkt.find('icmp'):
                protocol = "ICMP"
                details = f"{src_ip} -> {dst_ip} (Ping)"

            # TCP
            elif ip_pkt.find('tcp'):
                protocol = "TCP"
                details = f"{src_ip} -> {dst_ip}"

            # UDP
            elif ip_pkt.find('udp'):
                protocol = "UDP"
                details = f"{src_ip} -> {dst_ip}"

            else:
                protocol = "IP"
                details = f"{src_ip} -> {dst_ip}"

        output = f"[{timestamp}] {src} -> {dst} | {protocol} | {details}"

        log.info(output)
        self.log_file.write(output + "\n")
        self.log_file.flush()


def launch():
    log.info("packet_logger module launched.")
    PacketLogger()
