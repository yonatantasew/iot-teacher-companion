"""
Module 6: Security, Privacy, and Trust Management
STRIDE Threat Modeling, Hardware Root of Trust (ATECC608/TPM), ECDSA Cryptographic Firmware Signing, and Dual-Bank A/B Secure OTA.
"""

MODULE_6 = {
    "id": 6,
    "title": "Security, Privacy, and Trust Management",
    "duration": "4 Hours (Hardware Security, Cryptography & Secure OTA)",
    "badge": "Security & Cryptography",
    "objective": "Apply the STRIDE threat modeling framework across all 4 IoT architectural tiers, integrate hardware Secure Elements and Root of Trust (ATECC608 / TPM 2.0 / ARM TrustZone), engineer an asymmetric ECDSA cryptographic firmware signing pipeline, and build a fail-safe dual-bank A/B bootloader with automated watchdog rollback.",
    "lecture": {
        "title": "Hardware Root of Trust and Fail-Safe OTA: Fortifying the IoT Attack Surface",
        "subtitle": "STRIDE Threat Modeling, Secure Elements, Asymmetric ECDSA Verification, and Dual-Bank A/B Bootloader Rollbacks",
        "sections": [
            {
                "heading": "1. Threat Modeling the IoT Attack Surface: The STRIDE Framework",
                "content": """Traditional cybersecurity focuses on securing servers behind corporate firewalls. In IoT, devices are physically deployed in the wild—anyone can pick up a sensor, desolder the flash memory chip, connect a logic analyzer to circuit board traces, or inject malicious CAN bus frames.

The STRIDE threat model analyzes vulnerabilities across all four architectural tiers:

1. Spoofing Identity:
An attacker connects a rogue device using forged credentials to publish fake telemetry, or a rogue server impersonates the cloud broker. Defense: Mutual TLS (mTLS) with hardware-secured private keys.

2. Tampering with Data:
Modifying firmware code in flash memory, or manipulating sensor data in transit over unencrypted RS-485 wires. Defense: Cryptographic firmware signing (ECDSA) and wire encryption (TLS 1.3 / DTLS).

3. Repudiation:
A device performs an actuation command (e.g., opens a valve), and the operator denies having authorized it. Defense: Non-repudiation audit trails with cryptographic digital signatures and append-only commit logs.

4. Information Disclosure:
Sniffing cleartext telemetry over Wi-Fi/cellular, or dumping device flash memory via JTAG hardware debug ports to steal proprietary algorithms. Defense: Disable JTAG in hardware eFuses, encrypt flash at rest (AES-XTS), and encrypt all network transport.

5. Denial of Service (DoS):
Flooding the MQTT broker with connection requests, or jamming LPWAN radio frequencies with RF noise. Defense: Hardware rate limiters, broker connection throttling, and frequency-hopping spread spectrum.

6. Elevation of Privilege:
Exploiting a buffer overflow in embedded C firmware to gain root execution or escape an edge container. Defense: Memory-safe languages (Rust), disabling root container privileges, and hardware memory protection units (MPU).""",
                "formula": "Risk Score = Probability (1-5) × Impact Severity (1-5)   |   STRIDE Coverage Matrix: 6 Threats × 4 Tiers = 24 Attack Vectors"
            },
            {
                "heading": "2. Hardware Root of Trust: Secure Elements, TPM 2.0, and ARM TrustZone",
                "content": """Software-only security is an illusion on physical hardware. If an adversary has physical access to a device, they can attach a chip programmer to the SPI flash memory and dump the entire binary image—extracting any API keys, Wi-Fi passwords, or private keys stored in code.

Hardware Root of Trust (RoT) provides immutable, silicon-enforced cryptographic boundaries:

1. Secure Elements (e.g., Microchip ATECC608A / NXP SE050):
• An ultra-secure auxiliary cryptographic co-processor connected via I2C.
• Hardware-Protected Key Storage: The device's private key is generated inside the chip and can NEVER be read out by software, not even by the main CPU!
• Cryptographic Acceleration: When an mTLS handshake requires a digital signature, the main MCU sends the challenge hash over I2C. The ATECC608 signs the hash internally and returns only the mathematical signature.
• Physical Tamper Defenses: Active metal mesh shields, internal clock frequency monitors, voltage glitch sensors, and automatic key-erasure circuitry if physical decapping is attempted.

2. Trusted Platform Module (TPM 2.0):
Standardized cryptographic coprocessor used on embedded Linux gateways and industrial PCs. Provides Platform Configuration Registers (PCRs) to measure and cryptographically verify the integrity of the BIOS, bootloader, and Linux kernel before booting (Measured Boot).

3. ARM TrustZone:
Silicon architecture partitioning the CPU core into two isolated worlds:
• Normal World: Runs standard FreeRTOS or Linux and untrusted user applications.
• Secure World: Runs a Trusted Execution Environment (TEE) managing cryptography, biometric data, and key storage. Normal World code cannot access Secure World memory, even with root privileges.""",
                "code": """// Microchip ATECC608 CryptoAuthLib: Hardware Challenge Signing
#include "cryptoauthlib.h"

int sign_mtls_challenge_in_hardware(const uint8_t* challenge_hash, uint8_t* signature_out) {
    // Private Key is locked in Slot 0 and CANNOT be extracted!
    // The chip executes ECDSA sign internally in hardware.
    ATCA_STATUS status = atcab_sign(0 /* Slot 0 */, challenge_hash, signature_out);
    if (status != ATCA_SUCCESS) {
        return -1; // Cryptographic signing failed
    }
    return 0; // Signature valid (64 bytes: R + S)
}"""
            },
            {
                "heading": "3. Cryptographic Firmware Signing: ECDSA and One-Time Programmable (OTP) eFuses",
                "content": """Remote Firmware-Over-The-Air (FOTA) updates are the most dangerous attack vector in IoT: if an adversary successfully uploads malicious firmware, they seize permanent control of the physical asset.

Asymmetric Cryptographic Signing Pipeline:
1. Key Pair Generation:
The enterprise generates an Asymmetric Key Pair (NIST P-256 or Ed25519) on an offline, air-gapped Hardware Security Module (HSM).
• Private Key: Kept strictly secret inside the enterprise vault. Never placed on devices!
• Public Key: Extracted and permanently burned into the microcontroller's One-Time Programmable (OTP) eFuses during factory manufacturing.

2. Release Build & Signing:
• The build server compiles the firmware binary (firmware.bin).
• Computes the cryptographic hash: SHA-256(firmware.bin) -> 32-byte digest.
• Signs the hash with the enterprise Private Key using ECDSA (Elliptic Curve Digital Signature Algorithm) to produce a 64-byte signature (R, S).
• Appends the signature and version header to produce the release bundle: signed_firmware.bin.

3. Bootloader Verification:
When the microcontroller boots, its ROM bootloader:
• Reads the public key hash from burned eFuses (which can never be altered).
• Recomputes the SHA-256 digest of the new firmware image.
• Verifies the signature using the Public Key.
• If even a single bit of the firmware has been modified, the cryptographic verification fails, and the bootloader rejects execution.""",
                "formula": "Verification: Verify(Digest_{SHA256}, Signature_{ECDSA}, PublicKey_{OTP}) == TRUE"
            },
            {
                "heading": "4. Fail-Safe Dual-Bank A/B Flash Partitioning and Watchdog Rollbacks",
                "content": """What happens if an OTA firmware update is interrupted by a dead battery at 50% download? Or what if the new firmware has a hidden bug that crashes upon connecting to Wi-Fi?
Without a dual-bank architecture, the device is 'bricked' and permanently dead in the field.

Dual-Bank A/B Flash Layout:
The microcontroller flash memory is divided into two identical, independent physical banks:
• Bank A (Active): Currently executing trusted firmware (Version 1.0).
• Bank B (Passive): Inactive staging area.

The 5-Step Fail-Safe OTA State Machine:
1. Download to Passive Bank: The device downloads the new firmware update directly into Bank B while continuing to execute normal operations from Bank A.
2. Cryptographic Validation: The bootloader verifies the ECDSA digital signature of Bank B. If corrupt or invalid, Bank B is erased; Bank A continues running unaffected.
3. Bootloader Pointer Swap: The bootloader updates an internal non-volatile flag: Active_Bank = B, Boot_Status = TRIAL_RUN.
4. Trial Boot & Hardware Watchdog: The device reboots into Bank B. An autonomous Hardware Watchdog Timer (WDT) starts a 60-second countdown.
5. The 'Mark Valid' Confirmation: The new firmware must successfully:
   • Initialize sensors.
   • Connect to the cellular/Wi-Fi network.
   • Perform an mTLS handshake with the cloud broker.
   • Publish an 'OTA Success' confirmation telemetry packet.
   Only when all checks pass does the firmware call boot_confirm(), clearing the trial flag.

The Automatic Rollback Guarantee:
If the new firmware triggers a kernel panic, memory corruption, or fails to connect to the network, it fails to call boot_confirm(). The hardware watchdog expires, forces a reboot, detects TRIAL_RUN failed, and automatically reverts the boot pointer back to Bank A! The device recovers instantly.""",
                "code": """# Python Dual-Bank A/B Bootloader Verification Logic
class DualBankBootloader:
    def __init__(self):
        self.active_bank = 'A'
        self.trial_mode = False

    def attempt_ota_switch(self, new_firmware_valid):
        if not new_firmware_valid:
            print("[REJECT] Signature invalid. Erasing Bank B. Remaining on Bank A.")
            return False
            
        print("[STAGE] Signature OK. Swapping boot pointer to Bank B (TRIAL MODE)...")
        self.active_bank = 'B'
        self.trial_mode = True
        return True

    def on_watchdog_timeout(self):
        if self.trial_mode:
            print("[ROLLBACK TRIGGERED] Watchdog expired before boot_confirm()!")
            print("[SAFE RECOVERY] Reverting boot pointer back to Bank A.")
            self.active_bank = 'A'
            self.trial_mode = False"""
            },
            {
                "heading": "5. Zero-Trust Network Architecture (ZTNA) & Global Regulatory Compliance",
                "content": """Modern IoT security abandons the obsolete 'castle-and-moat' model where devices inside a local network are automatically trusted. Zero-Trust Network Access (ZTNA) enforces the doctrine: 'Never Trust, Always Verify'.

Zero-Trust Principles for IoT:
• Micro-Segmentation: Field devices reside in isolated VLANs or private APNs; a compromised temperature sensor cannot open a network socket to an industrial PLC or corporate Active Directory.
• Least-Privilege Access: Devices are restricted by cloud broker ACLs to publishing only to their own unique topic path (e.g., 'sensors/{client_id}/telemetry'). Devices are forbidden from subscribing to wildcard topics ('#').
• Ephemeral Credentials: Static passwords are replaced with short-lived X.509 client certificates rotated automatically via EST (Enrollment over Secure Transport).

Global IoT Regulatory Standards:
• NIST IR 8259A / NIST SP 800-213: US federal IoT baseline requiring unique device identifiers, secure update pipelines, cryptographic protection of data at rest/transit, and logical interfaces.
• EU Cyber Resilience Act (CRA): Mandatory European law mandating Security-by-Design, prohibition of default passwords, documented Software Bill of Materials (SBOM), and mandatory 5-year security vulnerability patching.
• ISO/IEC 27001 & ISA/IEC 62443: Industrial automation cybersecurity standards enforcing zones, conduits, and cryptographic verification.""",
                "formula": "ZTNA Equation: Trust = Continuous Cryptographic Verification (Identity + Integrity + Context)"
            }
        ],
        "caseStudy": {
            "title": "Industrial Botnet Vulnerability Analysis: The Mirai and Verkada Disasters",
            "scenario": "In October 2016, the Mirai botnet compromised over 600,000 IoT devices (security cameras, DVRs, residential routers), launching a record-shattering 1.2 Terabit/second DDoS attack that crippled major internet DNS infrastructure (Dyn). In 2021, the Verkada breach exposed live video feeds from 150,000 corporate security cameras across hospitals, police stations, and Tesla factories.",
            "problem": "Both catastrophic breaches stemmed from foundational IoT architectural failures: devices shipped with factory-default hardcoded credentials (admin/12345), exposed unauthenticated Telnet/SSH management ports directly to the public internet, and lacked cryptographic firmware signing, allowing attackers to overwrite device flash memory with botnet malware.",
            "architecture": """1. Root of Trust: Elimination of hardcoded passwords; each camera provisioned at the factory with a unique private key locked inside an ATECC608 secure element.
2. Port Lockdown: Telnet and raw SSH ports permanently disabled; all device telemetry and management routed outbound over a single mTLS connection to an EMQX broker.
3. Cryptographic Signing: ROM bootloader enforces ECDSA signature checks on all incoming firmware chunks.
4. Automated Revocation: Cloud broker enforces dynamic Certificate Revocation Lists (CRL); if an individual camera is flagged as behaving abnormally, its certificate is revoked at the broker in milliseconds.""",
            "outcome": "Hardening the device architecture eliminated 100% of credential-stuffing attacks and blocked unauthorized firmware modifications, achieving full compliance with the EU Cyber Resilience Act."
        },
        "workedExample": {
            "title": "ECDSA Firmware Digital Signature Verification Walkthrough",
            "problem": "A release engineer compiles a 512 KB firmware update for an industrial controller. Walk through the step-by-step cryptographic mathematics of: (a) Computing the SHA-256 image digest, (b) Signing the digest using an ECDSA NIST P-256 private key, (c) Demonstrating how the bootloader verifies the signature using the burned OTP public key, and (d) Proving mathematically why modifying a single bit in the binary causes verification failure.",
            "stepByStepSolution": """Step 1: Compute Cryptographic Hash Digest
• Raw Firmware File: firmware.bin (524,288 bytes).
• Hash Algorithm: SHA-256.
• The SHA-256 compression function processes 512-bit message blocks through 64 rounds of bitwise logic, resulting in a fixed 256-bit (32-byte) digest:
  Digest e = SHA-256(firmware.bin) = 0x8F4A2C1B... (32 bytes).

Step 2: Generate ECDSA Digital Signature (Off-line Enterprise HSM)
• Elliptic Curve: NIST P-256 (secp256r1) over prime field F_p.
• Curve Equation: y^2 = x^3 - 3x + b (mod p), with base generator point G.
• Enterprise Private Key: Secret integer d.
• Algorithm:
  1. Generate cryptographically secure random integer k (the nonce).
  2. Compute curve point: (x1, y1) = k × G.
  3. Calculate signature component r = x1 mod n (where n is the curve order).
  4. Calculate signature component s = k^{-1} × (e + d × r) mod n.
• Output Digital Signature: Pair (r, s), exactly 64 bytes total.

Step 3: Bootloader Verification on Device
• Inputs available to bootloader:
  - Recomputed firmware digest: e' = SHA-256(received_firmware.bin)
  - Received signature: (r, s)
  - Public Key Q = d × G (verified against burned OTP hash).
• Bootloader Verification Math:
  1. Verify that r and s are integers in the range [1, n-1].
  2. Calculate w = s^{-1} mod n.
  3. Calculate u1 = e' × w mod n and u2 = r × w mod n.
  4. Compute point on curve: (x2, y2) = u1 × G + u2 × Q.
  5. The signature is VALID if and only if: x2 mod n == r!

Step 4: Demonstrating Single-Bit Tamper Rejection (Avalanche Effect)
• Suppose an attacker flips a single bit from 0 to 1 in byte 400,000 of the firmware.
• Due to the cryptographic Avalanche Effect of SHA-256, changing 1 bit changes approximately 50% of the bits in the 256-bit hash digest:
  e_tampered ≠ e.
• When the bootloader computes u1 = e_tampered × w mod n, the calculated curve point (x2, y2) moves to an entirely different coordinate on the elliptic curve.
• Result: x2 mod n ≠ r.
• Verification Result: REJECTED (Status 0). Bootloader immediately halts execution and wipes the flash bank.""",
            "conclusion": "Asymmetric ECDSA verification provides mathematical certainty that firmware originated from the authentic private key holder and has not experienced a single bit of tampering."
        }
    },
    "teacherNotes": {
        "eli5": "Dual-bank A/B firmware updates are like a trapeze artist who refuses to let go of the first safety bar until their hands are securely holding the second bar. You never jump into empty air! Bank A is the trusted bar you are holding; Bank B is the new bar. You only let go of Bank A after you have held Bank B for 60 seconds and verified everything is safe. If Bank B breaks, your safety harness automatically swings you back to Bank A.",
        "icebreaker": "Hold up a standard laptop and a small IoT sensor. Ask: 'If I steal this laptop, you have passwords, BitLocker disk encryption, and biometric fingerprint locks. What stops me from taking this IoT sensor, desoldering its flash chip, and reading all your enterprise secrets in 5 minutes?' Guide them to hardware secure elements.",
        "liveDemo": "Run the secure OTA signer script live in class: python3 labs/secure_ota_signer.py. Show the terminal generate an ECDSA private/public key pair, sign a firmware image, simulate a successful A/B bank swap, and then inject a 1-bit corruption to show the watchdog trigger an automated rollback back to Bank A.",
        "whiteboard": """DRAW THE DUAL-BANK A/B FLASH ROLLBACK TIMELINE ON THE CHALKBOARD:

+-----------------------------+-----------------------------+
|    FLASH BANK A (512 KB)    |    FLASH BANK B (512 KB)    |
|   [ ACTIVE: Firmware v1.0 ] |   [ PASSIVE: Staging Area ] |
+-----------------------------+-----------------------------+
               |                               |
               | (Device Running)              | (Download Firmware v2.0)
               |                               v
               |                    [ Cryptographic ECDSA Check ]
               |                         ├── Fail -> ERASE BANK B
               |                         └── Pass -> SWAP BOOT POINTER
               v                               |
+----------------------------------------------v------------+
|             REBOOT INTO TRIAL MODE (BANK B)              |
|        [ Hardware Watchdog Countdown: 60s ]               |
|                                                           |
|  ├── Connect Wi-Fi?     -> [ YES ]                        |
|  ├── mTLS Handshake?    -> [ YES ]                        |
|  └── Call boot_confirm() -> [ SUCCESS: Mark Bank B Perm ] |
|                                                           |
|  (IF SYSTEM CRASHES OR TIMEOUTS):                         |
|  └── [ HARDWARE WATCHDOG REBOOT -> AUTO-ROLLBACK TO A! ]  |
+-----------------------------------------------------------+""",
        "traps": [
            "The Missing Boot Confirm Trap: Forgetting to call 'boot_confirm()' inside the application firmware after an OTA update. The 60-second hardware watchdog timer expires, and the device rolls back to the old version forever.",
            "The Plaintext Flash Storage Trap: Storing cloud broker private keys or Wi-Fi passwords in raw SPI flash memory. An attacker with a $15 CH341A USB clip can dump the SPI flash in 30 seconds and extract the keys.",
            "The Symmetrical Key Trap: Using a shared AES-256 symmetrical key to encrypt firmware updates across a fleet. If an attacker extracts the AES key from a single sensor, they can decrypt and forge firmware updates for all 100,000 devices.",
            "The Over-the-Air Without Rollback Trap: Implementing single-bank in-place flash updates. If Wi-Fi cuts out at 70% download, the bootloader is corrupt and the device is permanently bricked."
        ],
        "faqs": [
            {
                "q": "Why are asymmetric keys (ECDSA) required for firmware signing instead of symmetric keys (AES)?",
                "a": "With symmetric keys (like AES), the exact same key used to sign the firmware must be stored on every single device to verify it. If an adversary physically reverse-engineers one device, they obtain the signing key and can forge firmware for the entire fleet! With asymmetric ECDSA, only the Public Key is stored on devices (which can only verify, never sign); the Private Key remains securely inside an air-gapped enterprise HSM."
            },
            {
                "q": "What is an eFuse in a microcontroller?",
                "a": "An eFuse (electronic fuse) is a microscopic physical link inside silicon. In factory state, the fuse is un-blown (binary 0). During manufacturing, applying a programming voltage physically vaporizes the silicon link (blowing the fuse to binary 1). Once blown, an eFuse can never be reset or un-blown. eFuses permanently lock hardware security configurations, such as burning public key hashes and permanently disabling JTAG debug ports."
            },
            {
                "q": "What is the difference between a Secure Element and a TPM?",
                "a": "A Secure Element (like the Microchip ATECC608) is a tiny, ultra-low-power 8-pin I2C chip optimized for constrained microcontrollers; it specializes in storing private keys and performing fast ECC/SHA operations. A TPM (Trusted Platform Module) is a more complex processor used on Linux gateways and PCs that provides measured boot (PCRs), platform attestation, and NVRAM storage."
            },
            {
                "q": "How does the EU Cyber Resilience Act (CRA) impact IoT manufacturers?",
                "a": "The EU CRA imposes mandatory legal requirements on all connected devices sold in Europe: default passwords are strictly prohibited, manufacturers must guarantee security vulnerability updates for at least 5 years, products must maintain an active Software Bill of Materials (SBOM), and severe security vulnerabilities must be reported to ENISA within 24 hours."
            },
            {
                "q": "What prevents an attacker from uploading an authentic older firmware version with a known security vulnerability (Downgrade / Replay Attack)?",
                "a": "Modern secure bootloaders enforce Anti-Rollback Protection using monotonic hardware counters (or eFuses). The firmware binary includes a version number. If the new firmware version number is lower than the value currently recorded in the monotonic hardware counter, the bootloader rejects execution even if the cryptographic signature is mathematically valid."
            },
            {
                "q": "Why is mutual TLS (mTLS) considered a foundational component of Zero-Trust Network Access (ZTNA)?",
                "a": "ZTNA assumes that the underlying network (Wi-Fi, cellular, internet) is completely hostile and compromised. mTLS enforces mutual cryptographic proof of identity on every single connection; neither the client nor the server relies on IP addresses, firewall rules, or passwords, ensuring that only authenticated, untampered endpoints can communicate."
            }
        ]
    },
    "slides": [
        {
            "title": "Module 6: Threat Modeling the Physical IoT Edge",
            "bullets": [
                "Physical Accessibility: In IoT, adversaries can touch, disassemble, and probe device hardware.",
                "The STRIDE Framework: Spoofing, Tampering, Repudiation, Info Disclosure, DoS, Elevation of Privilege.",
                "The Microcontroller Reality: Software-only security fails when flash memory can be desoldered.",
                "Zero-Trust Architecture: Never Trust, Always Verify—enforced at the transport and application layers."
            ],
            "codeOrDiagram": "STRIDE Threat Matrix for IoT:\n• Spoofing:       Rogue sensor injecting fake data -> Mitigate: mTLS X.509 Certs\n• Tampering:      Modifying firmware in flash      -> Mitigate: ECDSA Secure Boot\n• Info Leak:      Sniffing cleartext radio         -> Mitigate: TLS 1.3 / AES-XTS\n• DoS:            Flooding cellular base stations  -> Mitigate: Hardware Rate Limits",
            "speakerNotes": "Remind software engineers that the threat model for IoT is radically different from web servers. A web server is locked in an AWS datacenter behind biometric security; an IoT sensor is taped to a streetlight where anyone with a ladder can access it."
        },
        {
            "title": "Hardware Root of Trust: Secure Elements & eFuses",
            "bullets": [
                "Secure Elements (ATECC608): Dedicated cryptographic silicon coprocessor connected via I2C.",
                "Zero Key Extraction: Private keys are generated inside the chip and can never be read by CPU.",
                "One-Time Programmable (OTP) eFuses: Vaporizing microscopic silicon links to lock keys permanently.",
                "ARM TrustZone: Hardware memory isolation dividing CPU into Secure and Non-Secure worlds."
            ],
            "codeOrDiagram": "Silicon Root of Trust:\n+--------------------+         I2C Bus         +----------------------+\n| Main MCU           | <---------------------> | Secure Element       |\n| (ESP32 / STM32)    |                         | (ATECC608A)          |\n| - Runs Application |   Sign(Hash, Slot 0)    | - Private Key Slot 0 |\n| - Untrusted Memory | ----------------------> |   (NEVER LEAVES SILICON) |\n+--------------------+   Returns 64B Signature | - Glitch Detectors   |\n                                               +----------------------+",
            "speakerNotes": "Show trainees why storing private keys in flash memory is negligence. Secure elements use active metal shields that self-destruct the keys if an attacker uses an electron microscope or acid to decap the silicon."
        },
        {
            "title": "Cryptographic Firmware Signing with ECDSA",
            "bullets": [
                "The Attack Vector: Malicious firmware updates grant total, permanent control of field assets.",
                "Asymmetric Paradigm: Private key lives exclusively inside enterprise HSM; public key on devices.",
                "NIST P-256 / Ed25519: Elliptic curve digital signatures producing compact 64-byte signatures.",
                "ROM Bootloader Verification: Cryptographic verification executes before the application boots."
            ],
            "codeOrDiagram": "Firmware Signing Flow:\n1. Compile: firmware.bin (512 KB)\n2. Hash:    Digest = SHA-256(firmware.bin) [32 Bytes]\n3. Sign:    Signature = ECDSA_Sign(Digest, Enterprise_PrivateKey) [64 Bytes]\n4. Bundle:  [Header] + [Signature] + [firmware.bin]\n\nDevice Verification:\nVerify(SHA256(bin), Signature, Burned_PublicKey) == TRUE -> BOOT!",
            "speakerNotes": "Walk through the math of asymmetric signing. Explain why symmetric keys (like AES passwords) cannot be used: if one sensor in the field is compromised, the shared AES key is stolen and the whole fleet is lost."
        },
        {
            "title": "Dual-Bank A/B Flash & Watchdog Rollback",
            "bullets": [
                "The Golden Rule: Never execute an in-place flash overwrite on an unmanned field device.",
                "Dual-Bank Partitioning: Bank A (Active Firmware) and Bank B (Staging Area).",
                "The Trial Boot: Rebooting into Bank B with a 60-second hardware watchdog countdown.",
                "Automatic Rollback: If firmware panics or fails network validation, watchdog reverts to Bank A."
            ],
            "codeOrDiagram": "Dual-Bank Flash Architecture:\n[ BANK A: Active v1.0 ] <== RUNNING\n[ BANK B: Staging v2.0 ] <== Download -> Verify ECDSA -> Swap Pointer\n             |\n             v\n[ TRIAL BOOT ] -> Watchdog (60s) -> Wi-Fi OK? -> Broker OK? -> boot_confirm()\n       |\n       +---> FAILED? (Crash/Timeout) -> HARDWARE AUTO-ROLLBACK TO BANK A!",
            "speakerNotes": "Explain the trapeze analogy. A properly engineered dual-bank bootloader makes it physically impossible to brick an IoT device during a remote firmware update."
        },
        {
            "title": "Zero-Trust Architecture & Global IoT Regulations",
            "bullets": [
                "Zero-Trust Network Access: Never trust local networks; verify every packet cryptographically.",
                "Micro-Segmentation: Isolating IoT devices in dedicated VLANs to prevent lateral network traversal.",
                "EU Cyber Resilience Act (CRA): Legal prohibition of default passwords; mandatory 5-year security updates.",
                "NIST IR 8259A: Federal IoT cybersecurity baseline for identity, patching, and data integrity."
            ],
            "codeOrDiagram": "Compliance Matrix:\n• Identity:   Unique per-device X.509 certificate (No default passwords!)\n• Transit:    TLS 1.3 / DTLS encryption (No cleartext Modbus over WAN!)\n• Storage:    AES-XTS flash encryption & secure element key storage\n• Lifecycle:  Signed dual-bank FOTA with automated rollback",
            "speakerNotes": "Conclude Module 6. Point out that IoT security is no longer an optional engineering feature; with the EU Cyber Resilience Act, non-compliant manufacturers face massive multi-million-euro fines and import bans."
        }
    ],
    "lab": {
        "title": "Cryptographic Firmware Signing & Dual-Bank A/B Rollback Simulation",
        "overview": "Trainees run an end-to-end cryptographic pipeline: generating an ECDSA key pair, signing an embedded firmware binary, simulating a dual-bank A/B bootloader swap, and observing an automated watchdog rollback upon bit-flip tamper injection.",
        "topology": """[ Build Pipeline ] ---> [ ECDSA P-256 Signer ] ---> [ Signed Firmware Bundle ]\n                                                            |\n                                                            v\n                                            [ Dual-Bank A/B Bootloader ]\n                                                ├── Bank A: Active v1.0\n                                                └── Bank B: Trial Run v2.0\n                                                        ├── Signature Valid? -> Swap\n                                                        └── Tampered? -> ROLLBACK!""",
        "virtualSteps": [
            "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
            "Launch the cryptographic signing lab script: python3 labs/secure_ota_signer.py",
            "Inspect the generated NIST P-256 key pair and the computed 64-byte ECDSA digital signature.",
            "Observe the successful Bank A -> Bank B pointer swap and the trial boot validation sequence.",
            "Watch the tamper injection experiment: a single bit is modified, the signature check fails, and the bootloader automatically rolls back to Bank A."
        ],
        "physicalSteps": [
            "Connect an ESP32 board to your computer via USB.",
            "Inspect the ESP32 partition table CSV file configured for two factory/OTA partitions (ota_0 and ota_1).",
            "Generate an ECDSA signing key using espsecure.py: 'espsecure.py generate_signing_key secure_boot_key.pem'.",
            "Burn the public key digest into the ESP32 eFuses using espefuse.py in development mode.",
            "Compile and flash an OTA update; observe the ESP-IDF 2nd-stage bootloader verify the RSA/ECDSA signature before booting."
        ],
        "verifyCommand": "python3 labs/secure_ota_signer.py",
        "emergencyTable": [
            {
                "symptom": "Device enters an infinite bootloop after OTA update",
                "cause": "The new firmware crashed before calling 'esp_ota_mark_app_valid_cancel_rollback()', causing the bootloader to revert to Bank A repeatedly.",
                "diagnosis": "Check serial console logs for watchdog timeout or unhandled panic.",
                "quickFixCmd": "python3 -c \"print('Ensure boot_confirm() is invoked immediately after network initialization in firmware')\""
            },
            {
                "symptom": "Bootloader rejects valid firmware with 'Signature verification failed'",
                "cause": "Endianness mismatch during hash calculation, or public key burned in eFuse does not match signing private key.",
                "diagnosis": "Verify public key fingerprint against burned eFuse digest.",
                "quickFixCmd": "python3 -c \"print('Verify SHA-256 digest of public key matches eFuse BLK2 hash')\""
            },
            {
                "symptom": "Microcontroller permanently bricked with 'eFuse already burned'",
                "cause": "Developer burned production security eFuses without enabling flash encryption, locking out debug interfaces.",
                "diagnosis": "Read eFuse register status with espefuse.py summary.",
                "quickFixCmd": "python3 -c \"print('In training labs, always use virtual simulation or development eFuses (do NOT burn permanent production fuses)')\""
            },
            {
                "symptom": "I2C communication with ATECC608 secure element times out",
                "cause": "Secure element entered low-power sleep mode without being sent the required I2C wake token pulse (SDA held low for 60 µs).",
                "diagnosis": "Check oscilloscope trace on I2C SDA line during wake sequence.",
                "quickFixCmd": "python3 -c \"print('Send 0x00 wake token byte over I2C and wait 1.5ms before issuing command')\""
            }
        ]
    },
    "exam": [
        {
            "q": "Why is storing private cryptographic keys in external SPI flash memory considered a fatal security vulnerability in physical IoT edge devices?",
            "options": [
                "SPI flash memory cannot store binary data.",
                "An attacker with physical access can easily connect a low-cost hardware clip to the SPI flash pins, dump the entire memory contents in seconds, and extract the private keys in plaintext.",
                "Flash memory loses its data when disconnected from Wi-Fi.",
                "SPI flash chips automatically delete keys after 24 hours."
            ],
            "correctIndex": 1,
            "explanation": "External flash memory chips are completely unencrypted and unprotected by silicon boundaries. Anyone with a $15 programmer can clip onto the chip and dump the firmware image to extract passwords, certificates, and private keys."
        },
        {
            "q": "In an asymmetric ECDSA firmware signing architecture, where does the signing Private Key reside, and where does the Public Key reside?",
            "options": [
                "Both keys are stored in a public GitHub repository.",
                "The Private Key is stored on every IoT sensor, and the Public Key is kept on the cloud server.",
                "The Private Key is kept strictly confidential inside an offline enterprise Hardware Security Module (HSM), while the Public Key is burned into One-Time Programmable (OTP) eFuses on each device.",
                "Neither key is stored; they are generated dynamically from random noise."
            ],
            "correctIndex": 2,
            "explanation": "Asymmetric cryptography requires that only the signing authority possesses the private key (locked in an enterprise HSM). Devices only need the public key (burned into silicon eFuses) to mathematically verify signatures."
        },
        {
            "q": "What is the primary role of the Hardware Watchdog Timer (WDT) in a dual-bank A/B fail-safe firmware update sequence?",
            "options": [
                "To accelerate download speeds over cellular networks.",
                "To start a countdown during the trial run of the new firmware bank; if the new firmware crashes or fails to validate cloud connectivity before the timer expires, the watchdog triggers a reboot that automatically reverts the boot pointer back to the old, known-good bank.",
                "To erase the device's serial number.",
                "To calculate the temperature of the flash chip."
            ],
            "correctIndex": 1,
            "explanation": "If new firmware has a critical bug that causes a crash or network lockup, it cannot call the 'confirm' function. The hardware watchdog counter expires, resetting the device and causing the bootloader to safely roll back to the previously functioning bank."
        },
        {
            "q": "Under the European Union Cyber Resilience Act (CRA) and modern Zero-Trust principles, which common historical practice in IoT device manufacturing is strictly outlawed?",
            "options": [
                "Using lithium batteries.",
                "Shipping devices with universal factory-default passwords (e.g. admin/admin or admin/12345).",
                "Connecting devices to the internet.",
                "Writing firmware in the C programming language."
            ],
            "correctIndex": 1,
            "explanation": "The EU Cyber Resilience Act legally bans universal default passwords. Every device must either generate a unique random password during factory provisioning or mandate cryptographic certificate-based authentication."
        }
    ]
}
