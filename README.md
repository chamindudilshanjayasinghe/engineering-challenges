# 🚀 Advanced Engineering Challenges & System Architecture

Welcome to my technical portfolio. This repository contains high-performance, production-ready solutions to complex software engineering, algorithmic, and system architecture challenges. 

As a Lead Software Engineer from Sri Lanka with a strong focus on Data Science and Cloud Architecture, I use this space to demonstrate clean code, optimal data structures, and scalable problem-solving.

## 📂 Repository Structure

This repository is organized by specific engineering challenges. Each section contains the solution, the chosen data structures, and an explanation of the architectural approach.

| Challenge | Domain | Core Technologies / Algorithms | Time Complexity |
| :--- | :--- | :--- | :--- |
| **[1. Unit Conversion Engine](./unit_conversion_graph.py)** | Graph Theory | Python, Bi-directional Graphs, BFS | O(V + E) |
| *(More solutions coming soon...)* | | | |

---

## 🛠 Highlighted Solutions

### 1. Unit Conversion Engine
A highly efficient algorithm that computes multi-step unit conversions based on a list of disconnected factual data.

* **The Problem:** Converting an amount between two units when only partial, disjointed conversion rates are provided.
* **The Architecture:** * Built a **bi-directional graph** in O(1) lookup time using Python's `collections.defaultdict`.
  * Implemented a **Breadth-First Search (BFS)** utilizing `collections.deque` to find the absolute shortest conversion path.
  * **Design Choice:** Using the shortest path minimizes mathematical operations, which significantly reduces floating-point rounding errors.
  * Engineered a state-tracking `set` to handle cyclical datasets and completely eliminate infinite loops.

---

## ⚙️ Getting Started

To run these solutions locally, follow these steps to set up a clean, isolated environment:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/chamindudilshanjayasinghe/engineering-challenges.git](https://github.com/yourusechamindudilshanjayasinghername/engineering-challenges.git)
   cd engineering-challenges