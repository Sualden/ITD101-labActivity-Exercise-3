# ITD101 - Lab 3: Architecture Comparison

## Overview
This project implements and compares two fundamental distributed database architectures: **Client-Server** and **Peer-to-Peer**. It is built using Python (`psycopg2`) and PostgreSQL running on Docker.

## Project Structure
- **Client-Server Implementation**: `get.py`, `post.py`, `put.py`, `delete.py`
  - These files interact with a central Coordinator (Node 1) to perform CRUD operations.
- **Peer-to-Peer Implementation**: `p2p-query.py`
  - This script acts as a distributed client, querying all nodes in the network to aggregate data.

## Prerequisites
- Docker Desktop
- Python 3.x
- `psycopg2` library (`pip install psycopg2`)

## Setup Instructions
1. **Initialize the Docker Network**:
   ```bash
   docker network create ddb-network
Launch Database Nodes:
Ensure you have the three PostgreSQL containers running on the ports specified in the scripts (e.g., 1001, 1002, 1003).

Initialize Database Tables:
Access each node and run the initialization SQL:

SQL
CREATE DATABASE university_db;
\c university_db;
CREATE TABLE students (
  student_id SERIAL PRIMARY KEY,
  name VARCHAR(100),
  department VARCHAR(50),
  gpa DECIMAL(3,2),
  year INT,
  campus VARCHAR(50)
);
How to Run
Client-Server Architecture
Run any of the CRUD operations. The client will communicate only with the Coordinator:

python post.py

python get.py

python put.py

python delete.py

Peer-to-Peer Architecture
Run the aggregation script. This will contact all nodes in the network to retrieve data:

python p2p-query.py

Deliverables
Docker configuration: See included commands.

Python Scripts: All CRUD and P2P logic implemented.

Lab Report: Analysis of architectural differences included in the submission.

