# Zaryab SecureAuth Sentinel

Zaryab SecureAuth Sentinel is a role-based internal platform that combines **Cybersecurity Monitoring (SOC)** and **Software Quality Assurance (SQA) White-Box Analysis** in a single system.

The project is designed to demonstrate how security operations and quality assurance can coexist in a real-world backend system, using one authentication flow and two specialized dashboards.

---

## 🔐 Authentication & Role-Based Access

The system uses **a single login page** with role selection:

- **SOC Analyst**
- **SQA Analyst**

After successful authentication:
- SOC Analysts are redirected to the **Security Alerts Dashboard**
- SQA Analysts are redirected to the **SQA White-Box Testing Dashboard**

No duplicate login pages are used.

---

## 🛡️ SOC Analyst Dashboard (Security Monitoring)

The SOC dashboard focuses on **cybersecurity monitoring and threat detection**.

### Key Features
- Brute-force attack detection based on IP behavior
- Automatic IP blocking after repeated failed attempts
- Secure session management
- Real-time security alerts
- Threat severity classification (Medium / High)
- Audit-style visibility of system activity

This dashboard behaves like a **lightweight SIEM**, allowing analysts to observe and respond to suspicious behavior.

---

## 🧪 SQA Analyst Dashboard (White-Box Testing)

The SQA dashboard focuses on **internal code quality and logic validation**, not attacks.

### Core Purpose
To analyze **how code behaves internally**, using white-box testing concepts such as:
- Path testing
- Decision coverage
- Control flow analysis

### Key Features

#### 1. Code Input & Analysis
- SQA analysts can paste backend or logic-related code directly into the dashboard
- Submitted code is stored in the backend for analysis and reporting

#### 2. White-Box Logic Analysis
The system analyzes:
- Conditional statements (`if / else`)
- Execution sequences
- Loops and decision points
- Entry and exit paths

This analysis focuses on **structure and logic flow**, not syntax compilation.

#### 3. Path & Decision Coverage
- Tracks which execution paths are possible
- Identifies covered and uncovered decision branches
- Helps validate logical completeness of the code

#### 4. Automated SQA Report
For each analysis, the system generates a report that includes:
- Logic flow summary
- Path and sequence findings
- Code quality verdict (Pass / Risk / Fail)
- Explanation of why the verdict was produced

#### 5. Data Persistence
- All submitted code and analysis results are stored
- Historical reports can be reviewed later
- Demonstrates handling of large and growing QA datasets

---

## 🧠 White-Box Testing Concepts Used

This project explicitly demonstrates:
- White-box testing
- Path testing
- Decision coverage
- Control flow validation
- Internal logic verification

These concepts align with standard SQA and ISTQB terminology.

---

## 🧰 Technology Stack

- **Backend:** Python (Flask)
- **Frontend:** HTML5, CSS3, Jinja2
- **Security Logic:** Custom Python modules
- **SQA Analysis:** Backend logic-based code inspection
- **Sessions:** Secure server-side session handling

---

## 🎯 Project Goals

- Combine **cybersecurity** and **software quality assurance** in one system
- Demonstrate real backend reasoning, not just UI
- Show how internal logic can be validated post-development
- Provide a professional, interview-ready project

---

## 📌 Author

**Developed by Zaryab**

This project is intended as a portfolio and learning project to demonstrate backend security, SQA white-box testing, and system design concepts.
