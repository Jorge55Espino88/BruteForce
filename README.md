# Context-Aware Corporate Password Audit Tool 🔒

An interactive security-auditing utility built in Python designed to evaluate password strength using a dual-layered analysis approach: context-aware dictionary mapping and brute-force simulation. This tool targets realistic corporate vulnerability patterns by dynamically replacing organizational metadata with generalized footprint templates.

## 🚀 Key Features

* **Contextual Template Matching:** Dynamically sanitizes input data by replacing company and department names with universal tokens (`<COMPANY>`, `<DEPARTMENT>`). This allows the dictionary engine to catch common corporate patterns (e.g., `Company2026!`) using standardized leak databases.
* **Dual-Stage Auditing Pipeline:** Executes an instant dictionary cross-reference sequence before deploying computationally heavy loops, maximizing performance and avoiding unnecessary hardware overhead.
* **Permutation Boundary Controls:** Integrates an alphanumeric brute-force simulation layer powered by `itertools.product` to evaluate how short or simple sequences withstand automated credential harvesting.
* **Precise Execution Benchmarking:** Utilizes high-precision monotonic timers (`time.perf_counter()`) to track data processing speeds down to fractions of a millisecond.

## 🛠️ Technical Stack

* **Language:** Python 3.x
* **Core Modules:** `itertools`, `string`, `time` (Standard Library)
* **Data Sources:** Real-world corporate leak dictionary matrices (`corporate_passwords.txt`).
* **Concepts:** Input Tokenization, String Interpolation, Microsecond Benchmarking, Big-O Combinatorial Explosion.

## 📦 Installation & Execution

1. Clone this repository to your local machine:
   git clone [https://github.com/YOUR_USERNAME/corporate-password-audit.git](https://github.com/YOUR_USERNAME/corporate-password-audit.git)
2. Navigate to the project root directory
3. Ensure your leak database dependency file (corporate_passwords.txt) is placed directly in the root folder alongside the script.
4. Execute the interactive security scanner
python main.py