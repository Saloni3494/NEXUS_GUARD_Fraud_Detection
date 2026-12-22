# 🎯 NexusGuard Analytics Platform

<div align="center">

### **Advanced Multi-Layer Financial Fraud Prevention**
*Detecting and neutralizing illicit money networks before they execute asset extraction.*

---

## 🌐 Live System Links
- **Command Center UI (Vercel)**: [https://nexus-guard-dashboard.vercel.app/](https://nexus-guard-dashboard.vercel.app/)
- **Core API Server (Render)**: [https://nexus-backend-rlah.onrender.com](https://nexus-backend-rlah.onrender.com)
- **AI Inference Engine (Hugging Face)**: [https://saloni3494-nexus-guard-ai.hf.space](https://saloni3494-nexus-guard-ai.hf.space)
- **Primary Datastore**: MongoDB Atlas Cluster

```text
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║  A single account transferring ₹500 to multiple peers might look normal. ║
║  But when viewed as part of a larger topology, it could be the central   ║
║  node of a 12-hop cycle designed to launder money through shell accounts.║
║                                                                          ║
║  Traditional row-by-row machine learning misses this structural pattern. ║
║  Our Graph Neural Network (GNN) identifies these shapes instantly.       ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝
```

</div>

---

## 📋 Table of Contents

- [The Scalability Problem](#-the-scalability-problem)
- [Multi-Tier Defense Strategy](#-multi-tier-defense-strategy)
- [GNN Performance Metrics (`MuleHunter-V5`)](#-gnn-performance-metrics-mulehunter-v5)
- [System Architecture](#-system-architecture)
- [Machine Learning Breakdown](#-machine-learning-breakdown)
- [Security Foundations](#-security-foundations)
- [Real-Time Processing Pipeline](#-real-time-processing-pipeline)
- [Dashboard Capabilities](#-dashboard-capabilities)
- [API Reference](#-api-reference)
- [Setup Instructions](#-setup-instructions)
- [Project Structure](#-project-structure)
- [Design Decisions](#-design-decisions)
- [Team Members](#-team-members)

---

## 🚨 The Scalability Problem

Today's digital banking ecosystems manage billions of transactions every month. Even a tiny fraction of fraudulent activity can lead to massive financial losses. Modern money laundering is a trillion-dollar global enterprise operating through highly coordinated networks.

Financial criminals rarely use a single, easily identifiable account. They distribute illicit funds across a complex web of transactions:

```text
Source 1 ──₹8,500──►  Proxy_A ──₹4,200──►  Proxy_D ──►  Main Syndicate
Source 2 ──₹6,300──►  Proxy_B ──₹3,900──►  Proxy_E ──►  Main Syndicate
Source 3 ──₹9,100──►  Proxy_C ──₹5,700──►  Proxy_F ──►  Main Syndicate
                                                               │
                                                        Funds Extracted
```

**Legacy security systems are insufficient.** They analyze each account in isolation, missing the broader network of malicious connections.

| Approach | Analytical Focus | Weakness |
|:---------|:-----------------|:---------|
| Rule-Based Checks | Simple threshold violations | Easily bypassed by splitting transactions |
| Traditional ML | Isolated account behaviors | Fails to detect coordinated group activity |
| Transductive GNNs| Fixed graph memorization | Unable to assess newly created accounts |
| **NexusGuard** ✅ | **Holistic topology assessment** | **Robust against evasive tactics** |

---

## 💡 Multi-Tier Defense Strategy

NexusGuard shifts the perspective from *"Is this individual transaction suspicious?"* to *"Is the network surrounding this transaction exhibiting malicious behavior?"*

```text
  ┌───────────────────────────────────────────────────────────────────┐
  │                                                                   │
  │   🛡️  LAYER 1 ── THE SHIELD         JA3 Client Hashing            │
  │        Blocks automated bot attacks during the TLS handshake      │
  │                                                                   │
  ├───────────────────────────────────────────────────────────────────┤
  │                                                                   │
  │   🧠  LAYER 2 ── THE NEURAL ENGINE  Graph Network Analysis        │
  │        Uncovers complex, multi-layered money laundering webs      │
  │                                                                   │
  ├───────────────────────────────────────────────────────────────────┤
  │                                                                   │
  │   🕸️  LAYER 3 ── THE OUTLIER TRAP   Enhanced Isolation Forest     │
  │        Detects novel, previously unseen behavioral anomalies      │
  │                                                                   │
  ├───────────────────────────────────────────────────────────────────┤
  │                                                                   │
  │   📦  LAYER 4 ── THE SECURE LEDGER  Cryptographic Hashing         │
  │        Ensures all system decisions are tamper-proof              │
  │                                                                   │
  └───────────────────────────────────────────────────────────────────┘
```

---

## 📊 GNN Performance Metrics (`MuleHunter-V5`)

> Recorded in [`Model/shared-data/eval_report.json`](Model/shared-data/eval_report.json) and [`Model/shared-data/model_meta.json`](Model/shared-data/model_meta.json) · Bank of India `DataSet.csv` (9,082 accounts, 3,924 features) · CPU-only

**Test Set — Optimal Validation Threshold (`0.6949`)** (`n = 1,817`: `1,801` safe, `16` fraud):

```text
┌──────────────────┬──────────────────┬──────────────────┬──────────────────┐
│    AUC-ROC       │    F1 Score      │    Precision     │    Recall        │
│    0.9524        │    0.3043        │    0.2333        │    0.4375        │
│  Strong ranking  │  Severe imbal.   │  7 / 30 flagged  │  7 / 16 caught   │
├──────────────────┼──────────────────┼──────────────────┼──────────────────┤
│  False Pos Rate  │  Feature Space   │  Hidden Dim      │  Threshold       │
│  1.28% (23/1801) │  3,924 inputs    │  128 channels    │  0.6949 (tuned)  │
└──────────────────┴──────────────────┴──────────────────┴──────────────────┘
```

**Split & Threshold Comparison (from `Model/shared-data/eval_report.json`):**

| Split | Threshold | AUC-ROC | F1 Score | Precision | Recall | TN | FP | FN | TP |
|:------|:---------:|:-------:|:--------:|:---------:|:------:|---:|---:|---:|---:|
| **Test** | `0.6949` (tuned on val) | `0.9524` | `0.3043` | `0.2333` | `0.4375` | `1,778` | `23` | `9` | `7` |
| **Test** | `0.5000` (default) | `0.9524` | `0.0767` | `0.0401` | `0.8750` | `1,466` | `335` | `2` | `14` |
| **Validation** | `0.6949` (tuned on val) | `0.9906` | `0.5263` | `0.4000` | `0.7692` | `1,425` | `15` | `3` | `10` |

**Confusion Matrix (Test Set, threshold `0.6949`):**

```text
                      Predicted Safe    Predicted Fraud
   Actual Safe             1,778              23
   Actual Fraud                9               7
```

> **Dataset Split Counts:** Train `5,812` (`5,760` safe / `52` fraud) · Validation `1,453` (`1,440` safe / `13` fraud) · Test `1,817` (`1,801` safe / `16` fraud) · Total `9,082` (`9,001` safe / `81` fraud, `0.89%` prevalence).
>
> **Important Note on Class Imbalance:** While AUC-ROC is high (`0.9524` test, `0.9906` val), at `0.89%` fraud prevalence even a `1.28%` false positive rate (`23` false alarms out of `1,801` safe nodes) lowers precision to `0.2333` and F1 to `0.3043` on the test split. Note that [`ai-engine/README.md`](ai-engine/README.md) documents a separate, earlier IEEE-CIS experiment and does not correspond to `Model/shared-data/eval_report.json`.

---

## 🏗️ System Architecture

```text
  ┌─────────────────────────────────────────────────────────────────────┐
  │                    React/Next.js Client (Port 3000)                 │
  │       3D Graph Visuals · Activity Dashboards · Forensics            │
  └──────────────────────────┬──────────────────────────────────────────┘
                             │  RESTful JSON API
  ┌──────────────────────────▼──────────────────────────────────────────┐
  │                  Spring Boot Server (Port 8082)                     │
  │                                                                     │
  │    Transaction Flow → 14-Step Reactive Processing                   │
  │    Step 8 triggers parallel AI model evaluations ─────────────────► │
  │    Step 9 combines and weights all incoming scores ───────────────► │
  └──────┬────────────────────────┬──────────────────────┬─────────────┘
         │                        │                      │
  ┌──────▼──────────┐   ┌─────────▼────────────┐   ┌────▼───────────────┐
  │  GNN Service    │   │   EIF Service        │   │  Network Defense   │
  │  FastAPI (8001) │   │   FastAPI (8000)     │   │  Edge Security     │
  │                 │   │                      │   │                    │
  │  SAGE→GAT→SAGE  │   │  Isolation Forest    │   │  JA3 validation    │
  │  O(1) caching   │   │  SHAP Explanations   │   │  Rate limiting     │
  │  Sub-graph gen  │   │  Feature processing  │   │  Device tracking   │
  └─────────────────┘   └──────────────────────┘   └────────────────────┘
                                     │
  ┌──────────────────────────────────▼──────────────────────────────────┐
  │               MongoDB Atlas (Highly Available Cluster)              │
  │       Entity models · Network relationships · Audit logs            │
  └─────────────────────────────────────────────────────────────────────┘
```

### Technology Stack

| Layer | Technologies Used |
|:------|:------------------|
| **Frontend** | Next.js 14, Tailwind CSS, WebGL/Canvas Graphics |
| **Backend Core** | Spring Boot 3, WebFlux, Resilience4j |
| **AI/Deep Learning**| PyTorch 2.3.1, PyTorch Geometric, SAGEConv/GATConv |
| **Anomaly Engine** | Extended Isolation Forest, RobustScaler, SHAP |
| **Graph Operations**| NetworkX 3.3, PageRank, Louvain modularity |
| **Database** | MongoDB Atlas |
| **Security** | JA3 hashing, Merkle Trees |
| **Hosting** | Docker, Vercel, Render, Hugging Face |

---

## 🧠 Machine Learning Breakdown

### Data Preprocessing & Network Creation

**Background**
To fully leverage our Graph Neural Network, we must convert tabular banking records into a connected graph. The provided Bank of India dataset includes 9,082 unique accounts, each with 3,924 numeric features. Each account is labeled as either safe (0) or fraudulent (1). Since GNNs require network structure, our pipeline transforms these isolated records into an interconnected web.

**Data Reality**
The dataset mirrors the real-world rarity of financial fraud:
- **Total Entities**: 9,082
- **Legitimate**: 9,001
- **Illicit**: 81
- **Fraud Ratio**: 0.89%

**Processing Pipeline**
1. **Cleaning**: Handling missing values and duplicates creates a clean `9082 × 3924` feature matrix.
2. **Normalization**: Min-Max scaling to `[0, 1]` ensures that features with large ranges don't dominate the distance calculations.
3. **Graph Construction (k=5)**: Because explicit transaction paths between nodes aren't always provided, we compute Euclidean distances across all 3,924 features. Each account is linked to its 5 most behaviorally similar peers, generating 90,820 edges.
4. **PyG Compilation**: The scaled features, connectivity matrix, and labels are combined into a PyTorch `Data` object (`processed_graph.pt`).
5. **Data Splitting**: The 0.89% class imbalance is strictly maintained across training, validation, and test sets.

**The Proximity Advantage**
Traditional models look at features in isolation. By grouping similar behaviors into a network, our system lets risk indicators spread to nearby nodes, instantly revealing synchronized laundering rings that would otherwise go unnoticed.

---

### Automated Feature Engineering & Selection

**Strategic Feature Check**
The problem statement highlights 18 candidate features (`F115`, `F321`, `F527`, `F531`, `F670`, `F1692`, `F2082`, `F2122`, `F2582`, `F2678`, `F2737`, `F2956`, `F3043`, `F3836`, `F3887`, `F3889`, `F3891`, `F3894`) within the 3,924-column dataset.

`ai-engine/feature_analysis.py` trains a balanced `RandomForestClassifier`, logs its holdout test ROC-AUC as a sanity check, and evaluates each bank-highlighted column using **exact column matching** and **Random Forest Gini (mean decrease in impurity) importance**. Each feature is classified strictly against the configured criteria (default: `importance > 0.0` and `rank <= 100/3924`):

- `VERIFIED`: exact column match, Gini importance `> min_importance`, and ranked within `top_k`.
- `LOW_SIGNAL`: exact column match with positive importance, but below the rank/importance threshold.
- `ZERO_IMPORTANCE`: exact column match with `0.0` Gini importance.
- `MISSING`: column not found in the feature matrix.

```bash
python ai-engine/feature_analysis.py --top-k 100 --min-importance 0.0
```

> **Dataset Availability:** `shared-data/DataSet.csv` and `shared-data/processed_graph.pt` are not committed to this repository, so no live verification transcript is checked in. Re-run the command above against your local dataset to generate actual ranks and importances. Note that Gini importance is a tree-based heuristic (not permutation importance or SHAP) and should be interpreted alongside the holdout ROC-AUC.

**Algorithmic Normalization**
Rather than aggressively dropping the remaining thousands of features and losing latent signals, we pass the full, normalized matrix `[0, 1]` into the Graph Neural Network. This ensures that Euclidean distance-based edge generation remains balanced, allowing the GNN to learn directly from all 3,924 features without manual pre-weighting.

---

### GNN Structure: SAGE → GAT → SAGE

```text
  Input Features (3924 dimensions)
       │
       ├──── Residual Connection (3924 → 64) ────────────────────────────┐
       │                                                                 │
    SAGEConv(3924 → 128) → BatchNorm → ReLU → Dropout(0.10)              │
       │                                                                 │
    GATConv(128 → 128, 4 heads) → BatchNorm → ReLU                       │
       │                                                                 │
    SAGEConv(128 → 64) → BatchNorm → ReLU                                │
       │                                                                 │
       └────────────────────────── Addition ─────────────────────────────┘
                                      │
                              Hidden State (64)
                                      │
             Linear(64 → 64) → BatchNorm → ReLU → Dropout(0.15)
             Linear(64 → 32) → ReLU → Dropout(0.05)
             Linear(32 → 2)  → LogSoftmax
                                      │
                             Final Fraud Probability
```

| Layer Type | Purpose |
|:-----------|:--------|
| **Initial SAGE** | Pulls in general behavior traits from linked nodes. |
| **GAT Layer** | Dynamically emphasizes the most critical neighbor connections. |
| **Final SAGE** | Combines the weighted insights into a cohesive node embedding. |
| **Residual Link**| Preserves original feature signals to prevent vanishing gradients. |

**Training Strategy:**

| Parameter | Value/Strategy | Reasoning |
|:----------|:---------------|:----------|
| Loss Function| `WeightedNLLLoss` | Essential for penalizing false negatives due to the 0.89% imbalance. |
| Optimizer | AdamW | Base learning rate of `1e-3` with weight decay. |
| Scheduler | ReduceLROnPlateau | Drops learning rate when validation accuracy plateaus. |
| Warm-up | 150 epochs | Allows the network to stabilize before potential early stopping. |
| Early Stop | 30 epochs | Terminates training if no improvement is seen for 30 consecutive checks. |

---

### Zero-Latency Caching

```text
  Post-Training Optimization
         │
         ▼
  Global Model Inference → Key-Value Store (scores, features)
                           Pre-calculated for all 9,082 nodes
         │
         ├── Existing Account Lookup → Instant Map Retrieval
         └── New Account Request → Dynamic Initialization → Neural Pass
```

To avoid expensive graph recalculations during real-time traffic, the system pre-computes and caches the final model outputs for all known accounts when the service boots up.

---

### Ring Detection Logic

Using a restricted depth-first search (DFS), the platform quickly maps out hazardous account clusters:

- 🔴 **Core Hubs** — Central accounts coordinating massive outbound transfers.
- 🟡 **Connectors** — Middlemen linking separate laundering groups.
- ⚪ **Outer Nodes** — Disposable accounts used to obscure the money trail.

Restricting the search depth ensures lightning-fast execution, avoiding the exponential delays of full cycle-detection algorithms on heavily connected graphs.

---

## 🔒 Security Foundations

### 🛡️ Principle 1 — Hardware Hashing

Botnets often rotate IP addresses to bypass standard blocks. However, their TLS/SSL handshake configurations (like cipher suites) remain static. We hash the `ClientHello` payload (creating a JA3 signature) to permanently identify and block malicious script execution.

---

### 🧠 Principle 2 — Network Context

Our GNN acts as the primary analytical engine. It looks at a user's digital neighborhood. Even if a transaction seems legitimate, if it originates from the center of a known fraud cluster, the network structure exposes the hidden risk.

---

### 🕸️ Principle 3 — Advanced Anomaly Slicing

Standard Isolation Forests partition data using parallel grid lines. Our enhanced version uses randomized angled cuts, which is crucial for detecting complex, multi-variable correlations that fraudsters use to mask their activities.

---

### 📦 Principle 4 — Immutable Audits

Every decision made by the system is cryptographically hashed and linked via a Merkle Tree.

```text
  1  Decision saved to database
  2  Async event fired
  3  Hash = SHA256(Txn ID + AI Score + Timestamp)
  4  Added to Merkle Root
  5  Root saved for forensic integrity
```

If an internal database is tampered with, the hash chain will break, ensuring that every AI verdict remains fully verifiable.

---

## ⚡ Real-Time Processing Pipeline

Incoming transactions are evaluated through a robust, 14-step reactive pipeline built with Spring WebFlux:

```text
  POST /api/transactions
           │
    ┌──────▼────────────────────────────────────────────────────┐
    │  Step 1   Data validation and schema checks               │
    │  Step 2   Initial save to datastore                       │
    │  Step 3   Capture metadata (IP, JA3, Headers)             │
    │  Step 4   Check against known blacklists                  │
    ├───────────────────────────────────────────────────────────┤
    │  Steps 5–7 PARALLEL TASKS                                 │
    │            Calculate network distance                     │
    │            Update rolling metrics                         │
    │            Map graph position                             │
    ├───────────────────────────────────────────────────────────┤
    │  Step 8   ∥  Isolation Forest  ‖  Graph Neural Network  ∥ │
    ├───────────────────────────────────────────────────────────┤
    │  Step 9   Combine AI scores and heuristics                │
    │  Step 10  Record system health metrics                    │
    │  Step 11  Apply Business Rules (ALLOW / WARN / DENY)      │
    │  Step 12  Final database update                           │
    │  Step 13  Return response to client                       │
    └──────┬────────────────────────────────────────────────────┘
           │  Background processing
    ┌──────▼──────┐
    │  Step 14    │  Generate Merkle Tree Hash
    └─────────────┘
```

**Score Composition**:

```text
  Final Risk =   40% (GNN Network Score)
               + 20% (EIF Outlier Score)
               + 25% (Historical Behavior)
               + 10% (Cluster Density)
               +  5% (Hardware Integrity)
```

**Routing Actions:**
- `Score < 0.45` → ✅ **ALLOW**
- `Score 0.45-0.75` → 🟡 **WARN**
- `Score > 0.75` → 🚫 **DENY**

---

## 📊 Dashboard Capabilities

The Next.js operational interface includes 9 distinct modules that share state to reduce API load.

| Component | Target Endpoint | Purpose |
|:----------|:----------------|:--------|
| **🎯 Simulator** | `POST /api/transactions` | Test the 14-step processing pipeline |
| **🧠 Topology** | `GET /network-snapshot` | Interactive 3D visualization of the graph |
| **🔬 Forensics** | Internal Logic | View SHAP values and outlier statistics |
| **🔑 Device Data**| Internal Logic | Monitor JA3 fingerprints and IP spread |
| **⚖️ Rule Engine**| Internal Logic | Break down the math behind the risk score |
| **💫 Hubs** | `GET /detect-rings` | Identify the most dangerous transaction loops |
| **🗂️ Groups** | `GET /cluster-report` | Categorize all 9,082 accounts by risk level |
| **⛓️ Audit Trail**| `GET /api/admin/stats` | Verify the cryptographic hashes of recent actions |
| **📈 Metrics** | `/metrics` | View system uptime, latency, and AI accuracy |

---

## 📡 API Reference

### GNN AI Service — `:8001`

```text
POST  /v1/gnn/score             Primary transaction risk evaluation
POST  /analyze-transaction      Detailed graph context for a specific transfer
GET   /detect-rings             Fetch current money laundering cycles
GET   /cluster-report           Get high-level community risk data
GET   /network-snapshot         Load nodes for the UI visualizer
GET   /health                   Check PyTorch model status
```

### Isolation Service — `:8000`

```text
POST  /v1/eif/score             Calculate anomaly score based on tabular data
GET   /health                   Verify server readiness
```

### Main API Gateway — `:8082`

```text
POST  /api/transactions              Trigger the full 14-step review process
GET   /api/health/ai                 Check connection to Python microservices
GET   /api/admin/stats               View processing speeds and block counts
```

---

## 🚀 Setup Instructions

### Prerequisites

```text
Python 3.10 / 3.11     (Required for PyTorch Geometric)
Java 17+
Node.js 20+
```

### 1 — Get the Code

```bash
git clone https://github.com/Rupali-2507/NEXUS_GUARD.git
cd NEXUS_GUARD
```

### 2 — Prepare the Data

Ensure the Bank of India dataset with 9,082 accounts is placed in the correct directory:

```text
shared-data/
├── DataSet.csv    ← Main dataset with 3,924 features
```
*(Note: System will also utilize `nodes.csv`, `transactions.csv`, and `processed_graph.pt` if pre-compiled).*

### 3 — Python Environment (Approx. 20 minutes)

```bash
cd ai-engine
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
```

**Install PyTorch Stack:**
```bash
pip install torch==2.3.1
pip install torch-geometric==2.5.3
pip install torch-scatter torch-sparse -f https://data.pyg.org/whl/torch-2.3.1+cpu.html
```

**Install General Packages:**
```bash
pip install fastapi uvicorn pydantic pandas numpy scikit-learn networkx
```

**Run Data Processing:**
```bash
python swap_data.py             # Creates network edges from tabular data
python train_model.py           # Trains the SAGE/GAT model
```

### 4 — Start the Servers

```bash
# Terminal 1 — Graph Inference API
cd ai-engine && uvicorn inference_service:app --port 8001

# Terminal 2 — Isolation Forest API
cd visual-analytics/eif_v_2 && uvicorn app.main:app --port 8000 --reload  

# Terminal 3 — Spring Boot Backend
cd backend && ./mvnw spring-boot:run

# Terminal 4 — Next.js Frontend
cd control-tower && npm install && npm run dev
```

Navigate to `http://localhost:3000` to view the dashboard.

---

## 📁 Project Structure

```text
nexus_guard/
│
├── ai-engine/                     ← PyTorch GNN implementation
│   ├── swap_data.py               ← Graph builder script
│   ├── train_model.py             ← Training pipeline
│   └── inference_service.py       ← FastAPI endpoints
│
├── visual-analytics/
│   └── eif_v_2/                   ← Extended Isolation Forest logic
│       └── app/                   
│
├── backend/                       ← Spring Boot Core API
│   └── src/main/java/...
│       ├── controller/            ← REST mappings
│       └── service/               ← The 14-step processing engine
│
├── control-tower/                 ← Next.js User Interface
│   └── src/app/dashboard/         ← UI components and panels
│
├── security-forensics/            ← JA3 and Merkle Tree utilities
├── docs/                          ← Architecture diagrams
│
├── shared-data/                   ← Ignored by Git (Data output folder)
│   ├── nodes.csv                  ← Cached account data
│   └── processed_graph.pt         ← Saved tensor data
│
└── contracts/                     ← Shared JSON schemas
```

---

## 🔬 Design Decisions

**Why GraphSAGE over standard GCN?**
Standard Graph Convolutional Networks (GCNs) require the entire graph structure to be fixed during training. If a new user joins, the model needs retraining. GraphSAGE solves this by learning how to aggregate information from local neighbors, allowing our system to score brand-new accounts instantly without recompiling the graph.

**Why track AUC-ROC instead of F1 during training?**
With only 0.89% of accounts being fraudulent, an F1 score is highly unstable if tied to a fixed 0.5 decision boundary. The AUC-ROC metric evaluates how well the model separates the two classes regardless of the specific threshold, keeping the learning process stable.

**Why use a restricted DFS for ring detection?**
Finding all possible cycles in a dense graph of 90,820 edges is mathematically expensive and will crash the server. By limiting the search to a maximum depth (e.g., 6 hops), we prioritize the most immediate and dangerous money laundering loops, completing the search in milliseconds.

---

## 👥 Team Members

| Member | Focus Areas |
|:-------|:------------|
| **Saloni** | ML Architecture · Core Backend · BOI Data Pipeline · GNN Development · Spring Boot 14-Step Flow · Resilience Management |
| **Prathamesh** | ML Engineer · Full Stack Developer · EIF Implementation · SHAP Logic · Next.js UI · Cloud Deployment Strategies |

---

## 📈 Future Development

**Short-Term**
- Add velocity metrics to analyze the speed of transactions between nodes.
- Implement Kubernetes definitions for better auto-scaling under heavy API load.

**Long-Term**
- Explore federated learning to allow different financial institutions to share graph insights without exposing raw user data.
- Transition cryptographic auditing to quantum-resistant algorithms.

---

## 🙏 References

- **Bank of India** — Provided the 9,082-node challenge dataset.
- **Hamilton et al.** — Research on Inductive Graph Representation.
- **Hariri et al.** — Extended Isolation Forest methodologies.
- **PyTorch Geometric** — Core graph deep learning library.
- **NetworkX** — Used for complex network traversal.

---

<div align="center">

<br />

```text
╔════════════════════════════════════════════════════════╗
║   Developed by Team SPectra                            ║
║                                                        ║
║   Fraudsters can mask their identities,                ║
║   but they cannot hide their transactional network.    ║
╚════════════════════════════════════════════════════════╝
```

<br />

</div>
