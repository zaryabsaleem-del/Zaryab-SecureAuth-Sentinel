# SQA Test Strategy: Zaryab SecureAuth Sentinel

**Project Lead:** Zaryab  
**Objective:** Ensure the integrity, security, and performance of the authentication sentinel system.

## 1. Scope of Testing
* **Functional Testing:** Validating login logic, session management, and dashboard data.
* **Security Testing:** Testing brute-force protections, IP blocking, and credential hashing.
* **UI/UX Testing:** Ensuring responsive design across `login.html` and `dashboard.html`.

## 2. Test Cases
| ID | Description | Expected Result |
|----|-------------|-----------------|
| TC-01 | Valid Login | System redirects user to Dashboard. |
| TC-02 | Invalid Login | System displays "Authorization Failed" and logs the attempt. |
| TC-03 | Brute-Force | After 5 failed attempts, the IP is added to the blocklist. |
| TC-04 | Unauthorized Access | Direct access to `/dashboard` without session redirects to login. |

## 3. Bug Reporting Procedure
All defects must be logged with:
* Severity (High/Medium/Low)
* Steps to Reproduce
* Actual vs. Expected Result

---
*Built by Zaryab*