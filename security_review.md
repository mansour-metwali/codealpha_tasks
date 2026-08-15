
# Secure Coding Review

## CodeAlpha Cyber Security Internship — Task 3

### 1. Project Overview

This project demonstrates a secure coding review of a simple Python Flask authentication application.

The review compares a vulnerable implementation with a secured implementation and documents the identified security issues, their risks, and recommended mitigations.

---

## 2. Technologies Used

- Python 3
- Flask
- Bandit
- Google Colab

---

## 3. Security Review Methodology

The application was reviewed using:

1. Static analysis with Bandit.
2. Manual source-code inspection.
3. Identification of security risks.
4. Risk and severity assessment.
5. Secure-code remediation.
6. A second Bandit scan to verify the remediation.

---

# 4. Security Findings

## Finding 1 — Flask Debug Mode Enabled

**ID:** B201  
**Severity:** High  
**Confidence:** Medium  
**Location:** `vulnerable_app.py:31`

### Description

The application was configured with Flask debug mode enabled.

### Risk

Debug mode can expose the Werkzeug debugger and may create a serious security risk if enabled in an exposed environment.

### Recommendation

Disable debug mode in production and use a production-grade WSGI server.

### Remediation

The secure version uses:

```python
app.run(debug=False)
