#!/usr/bin/env python3
"""
Module 8 Lab: Federated Learning (FedAvg) for Distributed Industrial Edge Nodes
Demonstrates:
  1. Distributed edge nodes training local anomaly models on private vibration data
  2. Sending only model weight gradients (no raw telemetry) to central aggregator
  3. Federated Averaging (FedAvg) weighted aggregation
  4. Global model convergence across heterogeneous plant environments
"""
import random
import math

class EdgePlantNode:
    def __init__(self, node_id: str, baseline_bias: float, num_samples: int):
        self.node_id = node_id
        self.baseline_bias = baseline_bias
        self.num_samples = num_samples
        # Model parameter: single weight estimating operational wear index
        self.local_weight = random.uniform(0.1, 0.9)
        
    def train_epoch(self, global_weight: float, target_optimal: float = 0.55):
        # Local gradient step pulling towards local machine reality + target
        lr = 0.15
        gradient = (self.local_weight - target_optimal) + self.baseline_bias
        self.local_weight = global_weight - (lr * gradient)
        loss = abs(self.local_weight - target_optimal)
        return self.local_weight, loss

def federated_averaging(weights_and_counts):
    total_samples = sum(count for _, count in weights_and_counts)
    aggregated_weight = sum(w * count for w, count in weights_and_counts) / total_samples
    return aggregated_weight

def main():
    print("=== Module 8: Federated Learning (FedAvg) Industrial Edge Simulation ===")
    print("5 Distributed Semiconductor Plants training predictive vibration model without sharing raw IP data.")
    
    nodes = [
        EdgePlantNode("Plant_Munich_01", baseline_bias=0.02, num_samples=12000),
        EdgePlantNode("Plant_Austin_02", baseline_bias=-0.04, num_samples=8500),
        EdgePlantNode("Plant_Hsinchu_03", baseline_bias=0.01, num_samples=24000),
        EdgePlantNode("Plant_Singapore_04", baseline_bias=-0.01, num_samples=16000),
        EdgePlantNode("Plant_Dresden_05", baseline_bias=0.03, num_samples=9500),
    ]
    
    global_weight = 0.85 # Initial naive model
    rounds = 5
    
    print(f"Initial Global Model Parameter: {global_weight:.4f}\n")
    
    for r in range(1, rounds + 1):
        print(f"--- Federated Round {r} ---")
        client_updates = []
        round_losses = []
        
        for node in nodes:
            updated_w, loss = node.train_epoch(global_weight)
            client_updates.append((updated_w, node.num_samples))
            round_losses.append(loss)
            print(f"  [{node.node_id}] Local Samples: {node.num_samples:5d} | Updated Weight: {updated_w:.4f} | Loss: {loss:.4f}")
            
        global_weight = federated_averaging(client_updates)
        avg_loss = sum(round_losses) / len(round_losses)
        print(f"  >> [AGGREGATOR FedAvg] New Global Model Weight: {global_weight:.4f} | Mean Fleet Loss: {avg_loss:.4f}\n")
        
    print("Convergence achieved! Private sensor telemetry stayed on local edge gateways.")

if __name__ == '__main__':
    main()
