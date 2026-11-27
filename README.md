# CRC-8 (Dallas/Maxim) Implementation in Python

## About the Project
This project implements the CRC-8 (Dallas/Maxim) error detection algorithm using Python. It demonstrates how CRC (Cyclic Redundancy Check) is used to detect data transmission errors in communication protocols.

## Features
- CRC-8 calculation from scratch using Python.
- Dallas/Maxim CRC-8 algorithm implementation.
- Data packet validation.
- Error detection through bit manipulation.
- Test cases with different input data.

## Technical Specifications
- **Algorithm:** CRC-8 (Dallas/Maxim)
- **Polynomial:** 0x31
- **Reversed Polynomial:** 0x8C
- **Initial Value:** 0x00
- **Bit Order:** LSB First
- **Final XOR:** 0x00

## Technologies
- Python 3

## Purpose
The main purpose of this project is to understand the working principle of CRC algorithms, implement error detection mechanisms, and explore their role in reliable data communication.

## How to Run

```bash
python crc.py
```

## Learning Outcomes
- Understanding CRC error detection algorithms.
- Working with bitwise operations (XOR, right shift).
- Understanding data integrity in communication protocols.
- Implementing and testing CRC calculations using Python.
