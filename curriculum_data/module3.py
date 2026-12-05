"""
Module 3: Connectivity, Networking, and Protocols
LPWAN (LoRaWAN, NB-IoT, 5G), Messaging Protocols (MQTT v3.1.1 vs v5.0, CoAP), Serialization (JSON vs CBOR vs Protobuf), and Wire Encryption (mTLS).
"""

MODULE_3 = {
    "id": 3,
    "title": "Connectivity, Networking, and Protocols",
    "duration": "4 Hours (Deep Protocol & Wireless Engineering)",
    "badge": "Protocols & Wireless",
    "objective": "Deep-dive into wireless physical layers (LoRaWAN CSS, NB-IoT PSM/eDRX, 5G mMTC/URLLC), master application messaging protocols (MQTT 3.1.1/5.0 QoS mechanics, CoAP over UDP), benchmark binary serialization formats (JSON vs CBOR vs Protobuf), and engineer mutual TLS (mTLS) certificate handshakes.",
    "lecture": {
        "title": "The Wireless Airwaves and Wire Protocols: From RF Modulation to Binary Serialization",
        "subtitle": "LoRaWAN Spreading Factors, Cellular Power Saving Modes, MQTT 5.0 Mechanics, Protobuf Varints, and mTLS Handshakes",
        "sections": [
            {
                "heading": "1. Wireless Physics: The Fundamental LPWAN Trilemma",
                "content": """Wireless engineering is constrained by the Shannon-Hartley Theorem, which dictates the maximum theoretical data transmission rate over a noisy channel:
C = B × log2(1 + S/N)   (where B is Bandwidth, S/N is Signal-to-Noise Ratio).

In IoT wireless design, this manifests as an inescapable Trilemma:
You can optimize for any TWO, but never all three:
1. Long Range (>10 km)
2. High Data Rate (>1 Mbps)
3. Low Battery Consumption (<10 µA sleep)

Standard Wi-Fi delivers high data rates (300 Mbps) over short range (30 m) while consuming massive power (150 mA). 
Low-Power Wide-Area Networks (LPWAN) sacrifice data rate completely (dropping to a few hundred bits per second) to achieve 15-kilometer line-of-sight range while operating on a single coin-cell battery for 10 years.""",
                "formula": "Shannon-Hartley Channel Capacity: C = B × log_2(1 + SNR)   |   Free-Space Path Loss: FSPL = 20·log10(d) + 20·log10(f) - 147.55 dB"
            },
            {
                "heading": "2. LoRaWAN: Chirp Spread Spectrum, Spreading Factors, and Device Classes",
                "content": """LoRa (Long Range) is a proprietary physical layer modulation developed by Semtech utilizing Chirp Spread Spectrum (CSS). The carrier frequency continually sweeps (chirps) across the channel bandwidth (typically 125 kHz). Because a chirp has a distinct frequency signature over time, the receiver can decode signals up to 20 dB BELOW the ambient thermal noise floor!

Spreading Factors (SF7 to SF12):
The Spreading Factor determines how many chirps represent a single data bit (2^SF chirps per symbol):
• SF7: Fastest data rate (~5.4 kbps), shortest Time-on-Air (ToA ~50 ms), lowest energy drain, shortest range (~2-5 km).
• SF12: Slowest data rate (~250 bps), longest Time-on-Air (ToA ~1,500 ms), highest energy drain, longest range (>15 km).
Adaptive Data Rate (ADR): The LoRaWAN network server automatically commands close devices to switch to SF7 to save battery, while stepping distant devices up to SF12.

LoRaWAN Device Classes:
• Class A (All devices / Battery-optimized): Bidirectional. The device sleeps 99.9% of the time. It only opens two short receive windows (RX1 and RX2) immediately following an uplink transmission. Downlinks cannot be sent to the device until the device decides to wake up and transmit!
• Class B (Beacon-synchronized): Device synchronizes with periodic gateway time beacons to open scheduled listening ping-slots.
• Class C (Continuous listening): Mains-powered devices (e.g., smart streetlights). The radio receiver is permanently powered on. Downlinks arrive with zero latency.""",
                "code": """# LoRaWAN Spreading Factor Symbol Duration Calculation
# Ts = (2^SF) / Bandwidth
def calculate_lora_symbol_duration(sf, bandwidth_hz=125000):
    num_chips = 2 ** sf
    symbol_duration_ms = (num_chips / bandwidth_hz) * 1000.0
    return symbol_duration_ms

# SF7:  1.02 ms per symbol
# SF12: 32.77 ms per symbol (32x longer Time-on-Air!)
print(f"SF7 Symbol: {calculate_lora_symbol_duration(7):.2f} ms")
print(f"SF12 Symbol: {calculate_lora_symbol_duration(12):.2f} ms")"""
            },
            {
                "heading": "3. Cellular LPWAN: NB-IoT vs LTE-M and Power Saving Modes (PSM & eDRX)",
                "content": """Standard cellular modems drain hundreds of milliamperes because they must constantly listen to paging channels from cellular towers to maintain active network synchronization. 3GPP introduced two revolutionary sleep modes for Narrowband IoT (NB-IoT) and LTE-M (Cat-M1):

1. Power Saving Mode (PSM) (3GPP Rel 12):
The IoT device enters a dormant state where its RF receiver and transmitter are completely shut down. The device remains registered on the cellular network core (HSS/UDM), retaining its IP address and security session. It wakes up only when its periodic TAU (Tracking Area Update) timer expires or when an internal sensor interrupt fires. In PSM, current consumption drops to 3 to 5 microamperes!

2. Extended Discontinuous Reception (eDRX) (3GPP Rel 13):
Allows the device to sleep between paging listening windows for extended intervals (e.g., up to 40 minutes in NB-IoT, compared to standard 2.56 seconds in consumer smartphones). This allows downlink messages to reach the device periodically without forcing continuous radio power draw.

NB-IoT vs. LTE-M:
• NB-IoT: 200 kHz bandwidth, ~20-60 kbps, stationary assets (smart meters), no voice, cannot do cell-tower handover without reconnecting.
• LTE-M (Cat-M1): 1.4 MHz bandwidth, ~300 kbps to 1 Mbps, mobile assets (vehicle tracking, asset tags), supports cell-tower handover and VoLTE voice.""",
                "formula": "Average Current = [ (I_active × T_active) + (I_psm × T_psm) ] / (T_active + T_psm)"
            },
            {
                "heading": "4. Application Messaging Protocols: MQTT v3.1.1 vs v5.0 and CoAP",
                "content": """MQTT (Message Queuing Telemetry Transport) is the de facto standard for enterprise IoT.

Quality of Service (QoS) Mechanics:
• QoS 0 (At most once / Fire and forget): 1 packet. The client transmits PUBLISH. No acknowledgment. If a packet drops on Wi-Fi, it is lost forever.
• QoS 1 (At least once): 2 packets. Client sends PUBLISH. Broker replies with PUBACK. If the client does not receive PUBACK within a timeout, it re-sends with the DUP flag set. (Can result in duplicate messages!).
• QoS 2 (Exactly once): 4-step cryptographic handshake:
  1. Client -> Broker: PUBLISH
  2. Broker -> Client: PUBREC (Publish Received)
  3. Client -> Broker: PUBREL (Publish Release)
  4. Broker -> Client: PUBCOMP (Publish Complete)
  Guarantees zero message loss and zero duplicates, but incurs 4 network round-trips.

MQTT v5.0 Advancements:
• User Properties: Arbitrary key-value metadata in packet headers (similar to HTTP headers) without parsing the payload.
• Message Expiry Interval: Broker discards stale telemetry if queued for disconnected subscribers.
• Topic Aliases: Replaces long topic strings ('factory/germany/munich/line1/motor03/vibration') with a 2-byte integer, cutting packet size by 80%.
• Shared Subscriptions ($share/group/topic): Distributes incoming message streams across a pool of backend microservices for horizontal load balancing.

CoAP (Constrained Application Protocol - RFC 7252):
Unlike MQTT (which requires TCP), CoAP runs over UDP. It provides a RESTful model (GET, POST, PUT, DELETE) with a tiny 4-byte binary header. Supports Confirmable (CON) vs Non-confirmable (NON) packets and the 'Observe' option (RFC 7641) for asynchronous pub/sub without TCP overhead.""",
                "code": """# MQTT v5.0 Shared Subscription & Topic Alias Concept
# Worker 1 and Worker 2 share the load equally:
client.subscribe("$share/analytics_cluster/factory/+/telemetry")

# CoAP 4-Byte Fixed Header Layout (over UDP):
# [ Ver (2b) | Type (2b: CON/NON/ACK/RST) | Token Length (4b) ] [ Code (8b: e.g. 0.01 GET) ] [ Message ID (16b) ]"""
            },
            {
                "heading": "5. Data Serialization: JSON vs. CBOR vs. Protocol Buffers",
                "content": """How data is encoded on the wire directly impacts cellular bandwidth costs, battery airtime, and CPU serialization overhead:

1. JSON (JavaScript Object Notation):
• Human-readable text format.
• Massive Wire Inefficiency: Every reading repeats text keys ('temperature', 'humidity', 'timestamp'), quotes, colons, and commas. A simple payload easily consumes 150 to 300 bytes.
• Parsing Overhead: Constrained MCUs must perform expensive string parsing and floating-point conversions.

2. CBOR (Concise Binary Object Representation - RFC 8949):
• Binary representation of JSON data types.
• Replaces text formatting with binary type tags and byte-length prefixes.
• Compresses payload size by 40% to 60% with zero schema required.

3. Protocol Buffers (Protobuf):
• Google's schema-compiled binary serialization format.
• Extreme Efficiency: Field names are completely stripped! Fields are identified solely by a 1-byte integer tag.
• Integer Compression: Uses Variable-Length ZigZag encoding (Varints), where small integers (0-127) consume only a single byte.
• Typical Wire Footprint: The same reading that consumed 240 bytes in JSON consumes only 28 bytes in Protobuf (an 88% reduction!).""",
                "code": """// Protocol Buffers Schema Definition (.proto)
syntax = "proto3";

message MotorTelemetry {
  uint32 device_id = 1;     // Field Tag 1 (1 byte varint)
  uint64 timestamp_ms = 2;  // Field Tag 2
  float temperature_c = 3;  // Field Tag 3 (4 bytes fixed32)
  float vibration_rms = 4;  // Field Tag 4 (4 bytes fixed32)
  uint32 rpm = 5;           // Field Tag 5
}
// Serialized binary output size: ~28 Bytes!"""
            },
            {
                "heading": "6. Wire Security: Transport Layer Security (TLS 1.3) and Mutual TLS (mTLS)",
                "content": """Transmitting industrial telemetry over unencrypted TCP is catastrophic: adversaries can sniff credentials or inject malicious actuation commands.

1. TLS 1.3 Improvements over TLS 1.2:
• 1-RTT Handshake: Reduced from two network round-trips to one, cutting connection latency by 50%.
• Zero-RTT (0-RTT) Resumption: Pre-shared keys allow returning devices to send encrypted data on the very first packet.
• Pruned Insecure Ciphers: Completely eliminated obsolete ciphers (RC4, DES, MD5, SHA-1).

2. Mutual TLS (mTLS) with X.509 Certificates:
Standard web browsing only authenticates the server (you verify the bank's certificate, but authenticate yourself with a password).
In enterprise IoT, passwords and static API tokens are banned because they can be extracted from stolen firmware.
Mutual TLS (mTLS) enforces two-way cryptographic verification:
• Step 1: The device verifies the Broker's Server Certificate against its pre-installed Root CA certificate.
• Step 2: The Broker demands the Client Certificate from the device.
• Step 3: The device presents its X.509 Client Certificate and signs a challenge using its private key (stored securely inside a hardware secure element).
• If the device certificate is expired, forged, or not signed by the enterprise Intermediate CA, the TLS handshake is aborted immediately at the transport layer before any application data is processed.""",
                "code": """# Python Paho-MQTT Client with Mutual TLS (mTLS) Configuration
import ssl
import paho.mqtt.client as mqtt

client = mqtt.Client(client_id="sensor_node_01", protocol=mqtt.MQTTv5)

# Configure mTLS with Root CA, Device Client Cert, and Device Private Key
client.tls_set(
    ca_certs="/certs/root_ca.crt",
    certfile="/certs/device_client.crt",
    keyfile="/certs/device_private.key",
    cert_reqs=ssl.CERT_REQUIRED,
    tls_version=ssl.PROTOCOL_TLS_CLIENT
)
client.connect("emqx.enterprise-iot.com", port=8883)"""
            }
        ],
        "caseStudy": {
            "title": "Cold-Chain Vaccine Fleet Monitoring across Sub-Saharan Africa",
            "scenario": "A global health agency deployed 20,000 portable solar-powered vaccine refrigerators mounted on off-road utility vehicles to transport temperature-sensitive vaccines across rural Africa. The requirement: log internal temperature every 30 seconds and guarantee alerts if temperature exceeded the strict +2.0°C to +8.0°C threshold.",
            "problem": "Initial field tests using standard cellular HTTP POST with JSON payloads failed catastrophically: cellular data overage bills exceeded $80,000 in month one because vehicles roamed across multiple national telco borders with expensive roaming data tariffs ($2.50 per megabyte). Furthermore, poor 2G/3G connectivity caused HTTP TCP handshakes to fail constantly.",
            "architecture": """1. Serialization: Switched from JSON (280 bytes) to Protocol Buffers (24 bytes), cutting data payload size by 91.4%.
2. Protocol: Replaced HTTP POST with MQTT v5.0 over TLS 1.3 with session resumption. Keep-alive intervals set to 1,800 seconds.
3. Cellular Connectivity: Multi-IMSI eUICC roaming SIM cards operating over NB-IoT and LTE-M with automatic carrier switching.
4. Anomaly Alerting: Implemented edge threshold detection; only excursions outside +2°C to +8°C trigger instant QoS 1 alerts, while normal readings are batched into a single 15-minute Protobuf envelope.""",
            "outcome": "Monthly data consumption dropped from 24.2 MB per vehicle down to 0.95 MB per vehicle. Roaming data costs fell from $80,000/month to $1,900/month, and battery operational life on vehicle auxiliary power extended from 12 hours to 6 days."
        },
        "workedExample": {
            "title": "LoRaWAN Time-on-Air (ToA) and Annual Fleet Cellular Cost Calculation",
            "problem": "Part A: A LoRaWAN sensor transmits a 20-byte payload on a 125 kHz bandwidth channel with Coding Rate 4/5. Calculate the Time-on-Air (ToA) for Spreading Factor 7 (SF7) versus Spreading Factor 12 (SF12). Part B: A fleet of 100,000 devices transmits telemetry every 60 seconds over cellular SIMs ($1.50 per MB). Calculate the annual cost difference between JSON (250 bytes) and Protobuf (35 bytes).",
            "stepByStepSolution": """Part A: LoRaWAN Time-on-Air Calculation
Formula: ToA = T_preamble + T_payload
Given: Bandwidth = 125,000 Hz, Preamble symbols = 8, Payload = 20 bytes, CR = 4/5.

• For SF7:
  Symbol duration Ts = (2^7) / 125,000 = 128 / 125,000 = 0.001024 s = 1.024 ms.
  Preamble duration = (8 + 4.25) × 1.024 ms = 12.54 ms.
  Payload symbols = 8 + max(ceil((8·20 - 4·7 + 28 + 16) / (4·7)) × 5, 0) ≈ 38 symbols.
  Payload duration = 38 × 1.024 ms = 38.9 ms.
  Total ToA (SF7) = 12.54 ms + 38.9 ms ≈ 51.4 ms.

• For SF12:
  Symbol duration Ts = (2^12) / 125,000 = 4096 / 125,000 = 0.032768 s = 32.77 ms.
  Preamble duration = (8 + 4.25) × 32.77 ms = 401.4 ms.
  Payload symbols ≈ 33 symbols.
  Payload duration = 33 × 32.77 ms = 1081.4 ms.
  Total ToA (SF12) = 401.4 ms + 1081.4 ms = 1,482.8 ms (1.48 seconds!).
  Key Insight: SF12 takes 28.8 times longer on the air than SF7, consuming 28.8x more battery energy!

Part B: Annual Cellular Fleet Cost Comparison (100,000 devices)
• Messages per device per day = 86,400 sec / 60 sec = 1,440 messages/day.
• Annual messages per device = 1,440 × 365 = 525,600 messages/year.
• Total Fleet Annual Messages = 100,000 × 525,600 = 52,560,000,000 messages/year.

• Option 1: JSON (250 bytes/message)
  Total Data Volume = 52,560,000,000 × 250 bytes = 13,140,000,000,000 bytes = 13,140,000 MB.
  Annual Cellular Bill @ $1.50/MB = 13,140,000 MB × $1.50 = $19,710,000 / year!

• Option 2: Protobuf (35 bytes/message)
  Total Data Volume = 52,560,000,000 × 35 bytes = 1,839,600,000,000 bytes = 1,839,600 MB.
  Annual Cellular Bill @ $1.50/MB = 1,839,600 MB × $1.50 = $2,759,400 / year!

• Total Financial Savings:
  Net Savings = $19,710,000 - $2,759,400 = $16,950,600 per year!""",
            "conclusion": "Switching from verbose JSON to compiled Protocol Buffers saves nearly $17 million annually across a 100,000-device enterprise fleet."
        }
    },
    "teacherNotes": {
        "eli5": "Spreading Factors in LoRaWAN are like speaking in a loud room. SF7 is speaking at normal speed when you are standing right next to your friend. SF12 is spelling out every single word very... slowly... and... loudly... when your friend is across a football field. It takes 30 times longer to say the sentence, but your friend can still understand you through the noise. Protobuf is like sending a telegram in shorthand code instead of writing a formal handwritten letter with flowery greeting sentences.",
        "icebreaker": "Ask the room: 'If I have two identical batteries and two identical radio transmitters, why would one battery last 10 years while the other dies in 4 months?' Lead them to explore radio Time-on-Air, Spreading Factors, and cellular sleep modes (PSM vs active listening).",
        "liveDemo": "Run the serialization benchmark script live: python3 labs/serialization_benchmark.py. Show the terminal output comparing the exact same sensor telemetry frame in JSON (280 bytes), CBOR (62 bytes), and Protobuf (28 bytes). Highlight the $541,000 annual cellular savings printed on screen.",
        "whiteboard": """DRAW THE WIRELESS LPWAN & SERIALIZATION SPECTRUM ON THE BOARD:

[ THE LPWAN TRADE-OFF TRILEMMA ]
                  Long Range (>15 km)
                         /\\
                        /  \\
                       /    \\  LoRaWAN (SF12)
                      /  ★   \\
                     /        \\
   Low Power (<10µA) ----------- High Data Rate (>100kbps)
   (LoRa / NB-IoT)                  (4G / 5G / Wi-Fi)

[ PROTOCOL SERIALIZATION WIRE FOOTPRINT ]
JSON:     {"device_id":1001,"temp_c":25.4,"vibration":0.42,"ts":1792257} (112 Bytes)
CBOR:     [A4 69 64 19 03 E9 64 74 65 6D 70 FB 40 39 66 ...]              (48 Bytes)
Protobuf: [08 E9 07 15 66 66 CB 41 1D D7 A3 D7 3E ...]                     (18 Bytes!)""",
        "traps": [
            "The LoRaWAN SF12 Trap: Setting all field sensors to fixed Spreading Factor 12 'just to be safe on range'. This causes massive radio channel collisions on the 1% European duty cycle, saturates the airwaves, and drains sensor batteries 28 times faster than SF7.",
            "The MQTT QoS 2 Overuse Trap: Using QoS 2 for routine temperature telemetry. The 4-step handshake causes severe network latency and CPU spikes on edge gateways without any practical engineering benefit over QoS 1.",
            "The Missing mTLS Revocation Trap: Deploying X.509 client certificates to 50,000 field devices without implementing an Online Certificate Status Protocol (OCSP) stapling or Certificate Revocation List (CRL) pipeline. When a sensor is physically stolen and reverse-engineered, the enterprise cannot revoke its access.",
            "The JSON Floating Point Rounding Trap: Serializing IEEE 754 double-precision floats to JSON strings with 14 decimal places ('24.12345678901234'), bloating the payload by 20 bytes per value for zero extra physical sensor precision."
        ],
        "faqs": [
            {
                "q": "What is the difference between LoRa and LoRaWAN?",
                "a": "LoRa is the proprietary physical radio modulation layer (Semtech Chirp Spread Spectrum) that defines how bits become radio waves. LoRaWAN is the open medium access control (MAC) and network protocol layer standard (LoRa Alliance) that defines device addressing, encryption (AppSKey, NwkSKey), join procedures (OTAA), and gateway routing."
            },
            {
                "q": "How does NB-IoT achieve deeper signal penetration into basements than standard 4G?",
                "a": "NB-IoT concentrates its transmit power into a narrow 180 kHz carrier (Power Spectral Density boost) and uses aggressive packet re-transmissions (up to 128 repeats). This provides a 20 dB link budget improvement (Maximum Coupling Loss of 164 dB vs 144 dB in standard LTE), allowing radio waves to penetrate thick concrete walls and subterranean manholes."
            },
            {
                "q": "Why does MQTT v5.0 introduce 'Topic Aliases'?",
                "a": "In hierarchical topic structures like 'enterprise/berlin/plant2/building5/line1/motor03/telemetry', the topic string alone consumes 65 bytes in every single packet. With Topic Aliases, the client and broker agree during the first publish that Topic Alias = 1 represents that string. Subsequent publishes replace the 65-byte string with a 2-byte integer, cutting network payload overhead dramatically."
            },
            {
                "q": "How does Protocol Buffers achieve such small binary sizes without keys?",
                "a": "Protobuf strips all text keys during compilation. In binary format, each field is encoded as a 'Tag' (combining Field Number and Wire Type into a single byte), followed directly by the raw binary value encoded as a Varint or fixed-width IEEE float. The receiving application uses the identical pre-compiled .proto schema to decode which field corresponds to which tag."
            },
            {
                "q": "Why is CoAP based on UDP rather than TCP?",
                "a": "TCP requires a 3-way handshake to establish a connection and maintains extensive connection state in kernel memory. On ultra-constrained 8-bit or 16-bit microcontrollers with only 2 KB of RAM, maintaining a TCP stack and re-transmission buffers is computationally prohibitive. CoAP uses lightweight UDP with application-layer confirmable (CON) retry logic."
            },
            {
                "q": "What is the security difference between standard TLS and Mutual TLS (mTLS)?",
                "a": "In standard TLS (one-way), only the server presents an X.509 certificate to prove its identity to the client (the client is authenticated via password or API key). In Mutual TLS (mTLS), BOTH the server and the client must present cryptographic X.509 certificates signed by a trusted Certificate Authority. This prevents unauthorized rogue hardware from connecting to the enterprise broker."
            }
        ]
    },
    "slides": [
        {
            "title": "Module 3: Wireless LPWAN Fundamentals",
            "bullets": [
                "The Shannon-Hartley Trilemma: Trade-off between Range, Data Rate, and Battery Life.",
                "LPWAN philosophy: Sacrifice bandwidth (bps instead of Mbps) to gain 15 km range on coin cells.",
                "LoRaWAN Chirp Spread Spectrum: Decoding signals up to 20 dB below ambient thermal noise.",
                "Spreading Factors: SF7 (fast, low airtime, short range) to SF12 (slow, high airtime, ultra-long range)."
            ],
            "codeOrDiagram": "LoRaWAN Spreading Factor Spectrum:\nSF7:  5.4 kbps | ToA: 50 ms   | Range: 3 km  | Battery: 10 Years\nSF8:  3.1 kbps | ToA: 90 ms   | Range: 5 km  | Battery: 7 Years\nSF10: 980 bps  | ToA: 370 ms  | Range: 10 km | Battery: 3 Years\nSF12: 250 bps  | ToA: 1500 ms | Range: 15 km | Battery: 1.2 Years (High Drain!)",
            "speakerNotes": "Show trainees why Spreading Factor selection is life or death for battery life. Emphasize Adaptive Data Rate (ADR) where the network server commands nodes to use the lowest possible SF."
        },
        {
            "title": "Cellular LPWAN: NB-IoT vs LTE-M & Sleep Modes",
            "bullets": [
                "The Cellular Problem: Continuous paging checks drain smartphone batteries within 24 hours.",
                "Power Saving Mode (PSM): Modems sleep in deep 3 µA states while retaining network registration.",
                "Extended Discontinuous Reception (eDRX): Sleeping between listening windows for up to 40 minutes.",
                "NB-IoT (200 kHz, stationary, deep penetration) vs LTE-M (1.4 MHz, mobile assets, VoLTE voice)."
            ],
            "codeOrDiagram": "3GPP Low-Power Sleep Modes:\nActive Uplink: [ 250 mA ] (Transmit 20 Bytes for 1.2s)\n    |\n    v\neDRX Window:   [ 15 mA ]  (Listen for Downlinks for 10s)\n    |\n    v\nPSM Sleep:     [ 0.003 mA ] (Deep Sleep for 24 Hours!)\nAverage Current: ~15 microamperes -> 12-Year Battery Lifespan",
            "speakerNotes": "Explain PSM: The cellular tower keeps the device's IP address and session alive in its database, so when the sensor wakes up, it transmits immediately without negotiating a fresh cellular attachment."
        },
        {
            "title": "MQTT 3.1.1 vs 5.0 & Quality of Service (QoS)",
            "bullets": [
                "QoS 0 (At most once): 1 packet, fire-and-forget. Best for high-frequency vibration streams.",
                "QoS 1 (At least once): 2 packets (PUBLISH + PUBACK). Guarantees delivery; duplicates possible.",
                "QoS 2 (Exactly once): 4-step handshake (PUBLISH, PUBREC, PUBREL, PUBCOMP). Zero duplicates.",
                "MQTT 5.0 Features: User Properties, Message Expiry, Topic Aliases, and Shared Subscriptions."
            ],
            "codeOrDiagram": "MQTT v5.0 Header Efficiency:\nTopic Alias = 0x0001 (Replaces 70-byte string with 2 bytes!)\nShared Subscription: $share/consumer_group_1/sensors/telemetry\nPacket Inspection: [Fixed Header (2B)] [Topic Alias (2B)] [Payload]",
            "speakerNotes": "Clarify the misconception that QoS 2 should always be used. In practice, QoS 1 with idempotent backend consumers is standard in 95% of enterprise production systems."
        },
        {
            "title": "Serialization Shootout: JSON vs CBOR vs Protobuf",
            "bullets": [
                "JSON: Verbose text format. Inefficient on cellular wire (250+ bytes per reading).",
                "CBOR: Schema-less binary JSON. Cuts wire size by 50% with minimal CPU overhead.",
                "Protocol Buffers (Protobuf): Compiled binary schema with field tags and zigzag varints.",
                "The Financial Impact: 88% bandwidth reduction saves millions of dollars on cellular SIM tariffs."
            ],
            "codeOrDiagram": "Payload Footprint Comparison (Same 5 telemetry fields):\nJSON:     280 Bytes  | $19.7M / year (100k fleet)\nCBOR:      62 Bytes  |  $4.3M / year (100k fleet)\nProtobuf:  28 Bytes  |  $1.9M / year (100k fleet) -> SAVE $17.8M/yr!",
            "speakerNotes": "Show trainees the actual byte layouts. Emphasize that in constrained IoT, text formats are an unforgivable engineering waste."
        },
        {
            "title": "Wire Security: TLS 1.3 & Mutual TLS (mTLS)",
            "bullets": [
                "Passwords and API keys in firmware are easily extracted from flash memory chips.",
                "TLS 1.3: 1-RTT handshake and 0-RTT session resumption for fast encrypted reconnection.",
                "Mutual TLS (mTLS): Server verifies client certificate; client verifies server certificate.",
                "Hardware Root of Trust: Private keys are generated and locked inside a secure element (ATECC608)."
            ],
            "codeOrDiagram": "mTLS Handshake Sequence:\nClient                             Server / Broker\n  |------- ClientHello (TLS 1.3) ------>|\n  |<------ ServerHello + ServerCert ----|\n  |------- ClientCert + DigitalSig ---->| (Hardware Private Key)\n  |====== [ Encrypted MQTT Telemetry ] ==|",
            "speakerNotes": "Wrap up Module 3. Stress that in modern enterprise IoT, mTLS is non-negotiable. Without client certificates, rogue hardware can impersonate legitimate sensors and poison industrial data lakes."
        }
    ],
    "lab": {
        "title": "Binary Serialization Benchmark & Mutual TLS Configuration",
        "overview": "Trainees run an empirical serialization benchmark comparing JSON, CBOR, and Protocol Buffers wire sizes, calculate 5-year enterprise fleet cellular costs, and configure an mTLS client connection with X.509 certificates.",
        "topology": """[ Synthetic Sensor Generator ]\n         ├── JSON Serializer (280 Bytes)\n         ├── CBOR Serializer (62 Bytes)\n         └── Protobuf Serializer (28 Bytes)\n                     |\n                     v (mTLS Port 8883 Encrypted Channel)\n             [ EMQX Secure Broker ]""",
        "virtualSteps": [
            "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
            "Execute the serialization benchmark script: python3 labs/serialization_benchmark.py",
            "Examine the raw byte dumps for JSON, CBOR, and Protobuf in the terminal output.",
            "Review the financial fleet analysis calculating annual cellular data costs across 10,000, 50,000, and 100,000 devices.",
            "Verify the wire footprint savings percentage (typically ~89% compression)."
        ],
        "physicalSteps": [
            "Flash an ESP32 microcontroller with an mTLS firmware sketch containing X.509 certificates.",
            "Configure the ESP32 to connect to an external Wi-Fi access point.",
            "Capture the Wi-Fi traffic using Wireshark on port 8883.",
            "Filter for 'tls.handshake.type == 11' (Certificate) and inspect the client certificate exchange.",
            "Confirm that application telemetry payloads are completely unreadable (encrypted ciphertext)."
        ],
        "verifyCommand": "python3 labs/serialization_benchmark.py",
        "emergencyTable": [
            {
                "symptom": "MQTT client connection rejected with 'ssl.SSLCertVerificationError: certificate verify failed'",
                "cause": "Device system clock is unset (year 1970), causing the TLS library to reject the certificate as not yet valid, or expired Root CA.",
                "diagnosis": "Check system time with 'date' command or NTP sync status.",
                "quickFixCmd": "python3 -c \"print('Synchronize system clock via NTP: sudo sntp -s pool.ntp.org')\""
            },
            {
                "symptom": "Protobuf decoding fails on cloud consumer with 'google.protobuf.message.DecodeError: Truncated message'",
                "cause": "Payload was transmitted over MQTT as a text string instead of raw binary bytes, corrupting null bytes (0x00).",
                "diagnosis": "Check if publisher called 'payload.encode()' or treated binary as UTF-8 string.",
                "quickFixCmd": "python3 -c \"print('Ensure payload is published as raw bytes: client.publish(topic, raw_proto_bytes)')\""
            },
            {
                "symptom": "LoRaWAN gateway shows 'CRC Error' for all incoming SF12 packets",
                "cause": "Low Data Rate Optimization (LDRO) mismatch between end-device and gateway settings for SF11/SF12.",
                "diagnosis": "Check if LDRO flag is enabled in device radio configuration.",
                "quickFixCmd": "python3 -c \"print('Enable LowDataRateOptimize in LoRa radio register when SF >= 11')\""
            },
            {
                "symptom": "Cellular modem refuses to enter PSM sleep state",
                "cause": "Cellular network operator rejected the requested Periodic TAU timer value in the AT+CPSMS command.",
                "diagnosis": "Query active network timer with 'AT+CPSMS?' to inspect network-assigned timers.",
                "quickFixCmd": "python3 -c \"print('Check SIM APN permissions with telecom carrier; some consumer SIMs disable PSM')\""
            }
        ]
    },
    "exam": [
        {
            "q": "Under the Shannon-Hartley Theorem and LPWAN physics, how does LoRaWAN achieve extreme transmission distances exceeding 15 kilometers using an ultra-low-power transmitter?",
            "options": [
                "By transmitting on microwave frequencies exceeding 60 GHz.",
                "By utilizing Chirp Spread Spectrum (CSS) and high Spreading Factors (SF12) to trade transmission data rate for link budget gain, allowing receivers to decode signals up to 20 dB below the ambient thermal noise floor.",
                "By deploying directional satellite dishes on every sensor.",
                "By using quantum entanglement between the node and the gateway."
            ],
            "correctIndex": 1,
            "explanation": "LoRa uses Chirp Spread Spectrum modulation. By spreading the signal across time with high Spreading Factors, the receiver integrates energy over a longer duration, enabling signal reception even when the radio signal is significantly weaker than ambient background noise (-20 dB SNR)."
        },
        {
            "q": "What is the primary operational difference between a LoRaWAN Class A device and a LoRaWAN Class C device?",
            "options": [
                "Class A devices are powered by solar panels, while Class C devices are powered by wind turbines.",
                "Class A devices only open short receive listening windows immediately following an uplink transmission (maximizing battery life), whereas Class C devices keep their radio receiver continuously powered on (enabling instant downlinks at the cost of high power consumption).",
                "Class A devices can only transmit text messages, while Class C devices transmit video.",
                "Class A devices do not use encryption."
            ],
            "correctIndex": 1,
            "explanation": "Class A is strictly battery-optimized: the node sleeps and can only receive commands in two short slots (RX1/RX2) right after it transmits. Class C is mains-powered and listens continuously, allowing low-latency downlinks."
        },
        {
            "q": "Why does switching from JSON to Protocol Buffers (Protobuf) provide significant financial and battery advantages in large cellular IoT fleets?",
            "options": [
                "Protobuf automatically encrypts data using military ciphers.",
                "Protobuf strips all text field names and encodes data into compact binary tags and varints, reducing wire payload size by 80% to 90%, which drastically cuts cellular data billing tariffs and radio transmission airtime.",
                "Protobuf eliminates the need for cellular base stations.",
                "JSON cannot store numbers larger than 100."
            ],
            "correctIndex": 1,
            "explanation": "JSON is a verbose, human-readable text format that repeats key strings on every message. Protobuf compiles schemas into dense binary formats using integer field tags and variable-length integer encoding (varints), cutting wire footprints by nearly 90%."
        },
        {
            "q": "In an enterprise IoT deployment using Mutual TLS (mTLS), what cryptographic action prevents a rogue adversary from successfully publishing malicious data to the MQTT broker, even if they know the broker's IP address and valid topic strings?",
            "options": [
                "The broker blocks all IP addresses outside the local country.",
                "The broker demands an X.509 client certificate and verifies that the client can sign a cryptographic challenge with a private key signed by the trusted enterprise Certificate Authority before completing the TLS handshake.",
                "The broker limits connections to 10 packets per second.",
                "The MQTT protocol requires typing a 6-digit SMS verification code on the sensor."
            ],
            "correctIndex": 1,
            "explanation": "Mutual TLS requires two-way authentication. The broker demands a client certificate and verifies the client's signature against its trusted Certificate Authority (CA) chain at the transport layer. Without a valid private key and trusted certificate, the TCP connection is instantly severed."
        }
    ]
}
