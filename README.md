
# Palettes Website QA Automation

## Project Overview

This project documents the Quality Assurance (QA) testing of the Palettes website using Python and Selenium WebDriver.

The objective is to evaluate website functionality, navigation, contact form behaviour, FAQ interactions, application download links, responsive layouts and screenshot evidence.

**Website:** https://www.palettes.co.za/

**Tester:** Sinethemba Khumalo  
**Role:** QA Software Tester Lead  
**Organisation:** EDHost  
**Testing Period:** December 2026

## Technologies and Tools

- Python 3
- Selenium WebDriver 4.54.0
- Google Chrome
- Git and GitHub
- CSV for screenshot evidence tracking

## Project Structure

```text
Palettes-Website-QA-Automation/
├── screenshots/
│   ├── TC003_Contact_Form/
│   ├── TC004_FAQ/
│   ├── TC005_App_Downloads/
│   └── TC006_Responsive/
├── .gitignore
├── README.md
├── requirements.txt
├── test_palettes.py
├── create_evidence_register.py
└── QA_Screenshot_Evidence_Register.csv
```

## Testing Scope

| Test ID | Test Area | Description |
|---|---|---|
| TC001 | Homepage Loading | Verify homepage loading and page title |
| TC002 | Navigation | Test About, Features and Contact navigation |
| TC003 | Contact Form | Inspect fields, visibility and validation |
| TC004 | FAQ | Test expansion and collapse of FAQ questions |
| TC005 | App Downloads | Verify download modal and four store links |
| TC006 | Responsive Testing | Evaluate desktop, tablet and mobile layouts |
| TC007 | Screenshot Evidence | Organise and verify screenshot evidence |

## Test Results

| Test Case | Result |
|---|---|
| TC001 – Homepage Loading | PASS |
| TC002 – Navigation | PASS |
| TC003 – Contact Form | PASS within scope |
| TC004 – FAQ | PASS |
| TC005 – App Downloads | PASS within scope |
| TC006 – Responsive Testing | PASS |
| TC007 – Screenshot Evidence | PASS |

**Overall QA Status: PASSED WITH FURTHER TESTING RECOMMENDED**

## Responsive Testing

The website was tested at the following viewport widths:

- Desktop: 1440px
- Tablet: 768px
- Mobile: 390px

No horizontal overflow was detected at the tested widths.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sinethembakhumalo33/Palettes-Website-QA-Automation.git
cd Palettes-Website-QA-Automation
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Selenium tests

```bash
python test_palettes.py
```

A compatible Google Chrome installation is required.

## Screenshot Evidence

The project contains 39 screenshots organised by test case.

The evidence register is:

`QA_Screenshot_Evidence_Register.csv`

It includes evidence IDs, test case references, screenshot filenames, folder locations, testing purposes and evidence status.

## Observations and Further Testing

1. Contact form submission and actual email delivery were not verified.
2. App Store and Google Play destinations were checked, but app installation was not tested.
3. Browser email validation checks syntax, not whether an email address or domain exists.
4. The mobile navigation menu should expose an appropriate `aria-expanded` attribute.
5. Further keyboard accessibility and screen-reader testing is recommended.
6. Additional cross-browser testing is recommended.

## QA Assessment

All seven test cases passed within their documented scope. The results provide evidence of the tests performed, their outcomes and areas requiring further investigation.

---

**Project:** Palettes Website QA Automation  
**Author:** Sinethemba Khumalo  
**Role:** QA Software Tester Lead

