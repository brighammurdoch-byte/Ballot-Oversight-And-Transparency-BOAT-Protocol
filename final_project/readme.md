# 🚤 Boat Protocol: Soulbound Voting System

This project implements a secure, on-chain voting system using Solana's **Token-2022** standard. 
It uses **Soulbound Tokens (SBTs)** to issue non-transferable "Voter ID" cards to users.

## 📂 Project Structure
* `programs/boat_final/src/lib.rs`: The **Rust Smart Contract** (The Engine).
* `setup_election.py`: Admin script to **Initialize** an election and **Register** voters.
* `cast_vote.py`: User script to **Cast a Vote** (burns the SBT).

## 🚀 How to Run the Simulation

### Prerequisites
* Python 3.10+
* Solana CLI Tools

### Step 1: Install Python Dependencies
```bash
pip install solana solders