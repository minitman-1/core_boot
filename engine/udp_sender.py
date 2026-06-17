# C:\Users\bernd\Documents\MALAB\EigPythonPrg\clothing_analysator\core_boot\engine\udp_sender.py

import socket
from config.obsbot_specs import DEFAULT_VISCA_PORT
from analysis.command_validator import ViscaAnalysisObject

class ViscaUdpEngine:
    """
    Core-Booth Layer 1 (Engine Layer):
    Verantwortlich für die physische Low-Level-Kommunikation via UDP.
    Kapselt VISCA-Befehle im offiziellen Sony VISCA-over-IP Container für die OBSBOT Tail Air.
    """
    def __init__(self, camera_ip: str, port: int = DEFAULT_VISCA_PORT):
        self.camera_ip = camera_ip
        self.port = port
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.socket.settimeout(1.5)  # Großzügiges Timeout für die Netzwerkstrecke
        self.sequence_number = 1     # Startwert für die obligatorische Protokoll-Sequenz

    def send_validated_command(self, validated_cmd: ViscaAnalysisObject) -> bool:
        if not validated_cmd.is_executable:
            print(f"[Engine ABBRUCH] Befehl blockiert! Grund: {validated_cmd.reason}")
            return False

        try:
            # Rohe VISCA-Bytes aus dem Analysis Object (z.B. 81 01 04 ...)
            visca_bytes = bytes.fromhex(validated_cmd.hex_payload)
            
            # --- SONY VISCA OVER IP PACKET ENCAPSULATION ---
            # Byte 0-1: Payload Typ (01 00 = VISCA Command)
            payload_type = b'\x01\x00'
            
            # Byte 2-3: Länge der VISCA-Payload (2 Bytes, Big Endian)
            payload_length = len(visca_bytes).to_bytes(2, byteorder='big')
            
            # Byte 4-7: Sequenznummer (4 Bytes, Big Endian) - Zwingend erforderlich für die Kamera-Akzeptanz
            seq_bytes = self.sequence_number.to_bytes(4, byteorder='big')
            
            # Vollständiges Paket: 8 Bytes Header + Payload
            full_packet = payload_type + payload_length + seq_bytes + visca_bytes
            
            print(f"[Engine SENDEN] {validated_cmd.command_key} (Seq: {self.sequence_number}) --> {self.camera_ip}:{self.port}")
            
            # Senden des gekapselten Pakets
            self.socket.sendto(full_packet, (self.camera_ip, self.port))
            
            # Sequenzzähler für das nachfolgende Paket inkrementieren
            self.sequence_number += 1
            
            # --- WARTE AUF DIE CODESIGNALISIERUNG DER KAMERA ---
            try:
                data, addr = self.socket.recvfrom(1024)
                print(f"[Engine ANTWORT] Kamera signalisiert (Hex): {data.hex().upper()}")
            except socket.timeout:
                print(f"[Engine INFO] Befehl abgesetzt, keine direkte Rückmeldung im Zeitfenster.")
                
            return True
            
        except Exception as e:
            print(f"[Engine SYSTEMFEHLER] Fehler bei Socket-Injektion: {str(e)}")
            return False

    def close(self):
        self.socket.close()
