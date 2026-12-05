#!/usr/bin/env python3
"""
Module 6 Lab: Cryptographic Firmware Signing & Dual-Bank A/B Bootloader Simulator
Demonstrates:
  1. Hashing firmware binary (SHA-256)
  2. Signing hash with private key (ECDSA / HMAC simulation)
  3. Edge device verification using public key in Hardware Root of Trust
  4. Dual-Bank A/B partition flip & Watchdog self-test
  5. Safe rollback if new firmware fails sanity check
"""
import hashlib
import hmac
import time
import os

SECRET_OEM_KEY = b"FACTORY_HW_ROOT_OF_TRUST_KEY_XYZ_2026"

class DualBankFlash:
    def __init__(self):
        self.bank_a_version = "v1.2.0"
        self.bank_b_version = "EMPTY"
        self.active_bank = "A"
        self.boot_counter = 0

    def print_state(self):
        print(f"  [FLASH PARTITION STATE] Active Bank: {self.active_bank} | Bank A: {self.bank_a_version} | Bank B: {self.bank_b_version}")

def oem_build_and_sign_firmware(version: str, code_content: bytes):
    fw_hash = hashlib.sha256(code_content).hexdigest()
    # Digital signature using Root-of-Trust key
    signature = hmac.new(SECRET_OEM_KEY, code_content, hashlib.sha256).hexdigest()
    return {
        "version": version,
        "content": code_content,
        "sha256": fw_hash,
        "signature": signature
    }

def edge_device_receive_ota(flash: DualBankFlash, package: dict, simulate_crash_on_boot: bool = False):
    print(f"\n>>> Step 1: Receiving OTA Package for {package['version']} (Size: {len(package['content'])} bytes) <<<")
    flash.print_state()
    
    # 1. Target inactive bank
    target_bank = "B" if flash.active_bank == "A" else "A"
    print(f">>> Step 2: Writing payload to inactive Bank {target_bank}...")
    
    # 2. Cryptographic signature check
    calculated_hash = hashlib.sha256(package["content"]).hexdigest()
    if calculated_hash != package["sha256"]:
        print("  [FATAL ERROR] SHA-256 Mismatch! Download corrupted. Aborting.")
        return False
        
    expected_sig = hmac.new(SECRET_OEM_KEY, package["content"], hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected_sig, package["signature"]):
        print("  [SECURITY ALERT] Signature Verification FAILED! Unauthorized firmware. Aborting.")
        return False
        
    print("  [VERIFIED] Signature and SHA-256 Validated against Root of Trust.")
    
    # 3. Commit to target bank
    if target_bank == "B":
        flash.bank_b_version = package["version"]
    else:
        flash.bank_a_version = package["version"]
        
    # 4. Set Boot Flag to target bank
    print(f">>> Step 3: Setting Bootloader Flag: Boot from Bank {target_bank} on next cycle.")
    flash.active_bank = target_bank
    flash.print_state()
    
    # 5. Reboot & Watchdog Verification
    print(">>> Step 4: System Rebooting into new firmware...")
    time.sleep(0.1)
    
    if simulate_crash_on_boot:
        print("  [WATCHDOG BARK] Kernel Panic! Hardware Watchdog Timer Expired (No heartbeat received within 5000ms).")
        print("  [AUTOMATIC ROLLBACK] Restoring previous Golden Bank...")
        flash.active_bank = "A" if target_bank == "B" else "B"
        flash.print_state()
        print(">>> System safely running on previous golden firmware. Device bricking PREVENTED!")
        return False
    else:
        print("  [WATCHDOG HEALTHCHECK] Sensor I2C bus OK, Network OK, Healthcheck PASS.")
        print("  [BOOTLOADER COMMIT] Setting Bank as permanently verified.")
        flash.print_state()
        print(">>> OTA Firmware Upgrade Successful!")
        return True

def main():
    flash = DualBankFlash()
    
    print("=== Module 6: Secure OTA Firmware Signer & A/B Rollback Demo ===")
    good_firmware = b"ARM_CORTEX_M4_FIRMWARE_BINARY_DATA_V1_3_0_PRODUCTION_OPTIMIZED"
    package = oem_build_and_sign_firmware("v1.3.0", good_firmware)
    
    print("\n--- Scenario 1: Flawed Firmware with Kernel Panic (Simulated Rollback) ---")
    edge_device_receive_ota(flash, package, simulate_crash_on_boot=True)
    
    print("\n--- Scenario 2: Successful Production Upgrade ---")
    edge_device_receive_ota(flash, package, simulate_crash_on_boot=False)

if __name__ == '__main__':
    main()
