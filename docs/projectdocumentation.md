# Multi-Agent Content Generation System

## Problem Statement
The objective is to design a modular, agent-based system that automatically generates
structured, machine-readable content pages from a fixed product dataset.

## Solution Overview
This system is built using multiple independent agents, each responsible for a single task.
The agents collaborate through an orchestrated pipeline to transform product data into
FAQ, Product Description, and Comparison pages in JSON format.

## Scope & Assumptions
- Only the provided product data is used
- No external APIs or research are performed
- Output is strictly machine-readable JSON

## System Design
The system follows a sequential agent workflow:

Parser Agent → Question Generator Agent →  
FAQ Agent / Product Page Agent / Comparison Agent →  
JSON Output Files

Each agent has clearly defined inputs and outputs, ensuring modularity and reusability.

[Product Data]
      ↓
[Parser Agent]
      ↓
[Question Agent]
      ↓
[FAQ | Product | Comparison Agents]
      ↓
[JSON Outputs]

## Agentic Architecture
The system is implemented using an orchestrator-based multi-agent architecture.
Each agent is autonomous and exposes a `handle(task)` interface.
The orchestrator dynamically coordinates agent execution through task passing,
ensuring clear separation of responsibilities and extensibility.

