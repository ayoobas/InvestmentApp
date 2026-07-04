# GEMINI.md

# Investment App Development Guide
**Tech Stack:** Django + Django REST Framework + Bootstrap 5 + CSS + JavaScript

---

# Project Overview

Build a modern full-stack Investment Management Application where investors can:

- Register an account
- Login securely
- Purchase an investment package
- Monitor investment performance
- View expected returns
- Receive dividends
- Manage their profile

The application should be clean, responsive, secure and professional.

---

# Frontend Design Guide

## Theme

Design a premium financial dashboard.

### Primary Colors

```
Background: #0b2e13
Cards: #123524
Navbar: #14532d
Sidebar: #0f3d20
Buttons: #1b5e20
Hover: #2e7d32

Text:
Primary: #FFD700
Secondary: #F7E27C
White: #ffffff

Border:
#255d35
```

---

## Fonts

Use

- Poppins
or
- Inter

Font weight:

- headings:700
- normal:500

---

## Bootstrap

Use Bootstrap 5.

Always use

- Cards
- Tables
- Badges
- Alerts
- Modal
- Progress bars
- Responsive Grid
- Sidebar Navigation
- Sticky Navbar

---

## Sidebar

Left fixed sidebar.

Menu

```
Dashboard

Register Investor

Investments

My Portfolio

Dividends

Profile

Logout
```

Sidebar background:

Dark Green

Active menu:

Yellow text with green background.

---

## Navbar

Top navbar

Display

```
Logo

Search (optional)

Notification icon

Investor Name

Profile dropdown
```

Navbar background:

Dark Green

Investor name color:

Yellow

---

## Dashboard

Dashboard should contain beautiful cards.

Top cards

```
Total Investment

Expected ROI

Investment Period

Maturity Value
```

Each card

- icon
- large amount
- small description

---

## Dashboard Sections

### Investment Summary

Show

```
Investment Package

Investment Date

Investment Amount

Expected ROI

Months Remaining

Status
```

---

### Investment Performance

Use Bootstrap progress bars.

Example

```
Investment Progress

75%
```

---

### Recent Activities

Bootstrap Table

```
Date

Action

Amount

Status
```

---

## Buttons

Primary

Dark Green

Text

Yellow

Hover

Light Green

Rounded

```
border-radius:12px;
```

---

## Forms

Beautiful Bootstrap cards.

Use floating labels.

Validation messages in red.

Buttons full width.

---

## Tables

Bootstrap striped table.

Hover effect.

Dark theme.

---

## Footer

Dark green.

Yellow text.

---

# Backend Guide

## Framework

Django

Django REST Framework

---

## Coding Style

Always use

Function Based Views

Example

```python
@api_view(['POST'])
def register(request):
    name = request.data.get("name")
```

Avoid Class Based Views unless specifically requested.

---

## Use

```
request.data.get()

request.POST.get()
```

Never use serializers unless requested.

---

# Database Models

---

## Investor Model

Fields

```python
name

age

gender

phone_number

email

address

bank_account

passport

password

date_registered
```

Passport should upload to

```
media/passports/
```

---

## InvestmentPackage Model

```python
name

amount

roi_percentage

duration_months
```

Populate automatically

Gold

```
£3000

30%

12 Months
```

Silver

```
£2500

30%

12 Months
```

Bronze

```
£2000

30%

12 Months
```

---

## Investment Model

```python
investor

package

investment_amount

roi_percentage

expected_profit

total_maturity

investment_date

maturity_date

status
```

Status

```
Pending

Running

Completed
```

---

## Dividend Model

```python
investment

amount

payment_date

status
```

---

# Authentication

Investor Registration

↓

Login

↓

Dashboard

↓

Invest

↓

Track Investment

↓

Receive Dividend

---

# Registration Page

Collect

```
Full Name

Age

Gender

Phone Number

Email

Residential Address

Bank Account Number

Passport Upload

Password

Confirm Password
```

---

# Login Page

```
Email

Password
```

After login

Redirect

```
Investor Dashboard
```

---

# Dashboard

Display

```
Welcome

Investor Name
```

Statistics

```
Amount Invested

Return On Investment

Investment Period

Total At Maturity

Dividend Paid
```

Buttons

```
Invest Now

Pay Dividend

View Profile
```

---

# Investment Flow

Investor clicks

```
Invest Now
```

Display

```
Gold Package

£3000

----------------

Silver Package

£2500

----------------

Bronze Package

£2000
```

Each package

Contains

```
Package Name

Amount

30% ROI

12 Months

Invest Button
```

---

# Investment Calculation

ROI

30%

Formula

```
profit = amount * 30 /100

maturity = amount + profit
```

Example

Gold

```
3000

Profit

900

Total

3900
```

Silver

```
2500

Profit

750

Total

3250
```

Bronze

```
2000

Profit

600

Total

2600
```

---

# Dashboard Information

Display


Investment Amount

Expected Profit

ROI

Investment Date

Maturity Date

Months Remaining

Total Maturity Amount

Dividend Paid

Status


---

# Pay Dividend Button

When clicked

Create

Dividend record

Update

Dividend Status

Paid


<!-- Display success alert. -->

---

 <!-- API Endpoints -->


POST
/register/

POST
/login/

GET
/dashboard/

POST
/invest/

GET
/investments/

GET
/profile/

POST
/pay-dividend/

GET
/dividends/

POST
/logout/
```

---

# Folder Structure


investment_app/

    accounts/

    investments/

    dashboard/

    templates/

        base.html

        login.html

        register.html

        dashboard.html

        investment.html

        profile.html

    static/

        css/

            style.css

        js/

            app.js

        images/

    media/

        passports/

    api/

    urls.py

    settings.py


---

# UI Components

Use

- Bootstrap Cards
- Bootstrap Navbar
- Bootstrap Sidebar
- Bootstrap Modal
- Bootstrap Toast
- Bootstrap Alerts
- Bootstrap Progress Bars
- Bootstrap Tables
- Bootstrap Pagination

---

# JavaScript

Use vanilla JavaScript.

Use Fetch API for AJAX requests.

Show loading spinner during requests.

Display Bootstrap Toast notifications for success and error messages.

Use confirmation dialogs before investment purchases and dividend payments.

---

# Security

- Django Authentication
- CSRF Protection
- Login Required Decorators
- Validate all inputs
- Secure media uploads
- Prevent duplicate investments where applicable

---

# Responsive Design

Support

- Desktop
- Tablet
- Mobile

Sidebar should collapse on smaller screens.

---

# Overall Look and Feel

The application should resemble a modern fintech investment platform with:

- Premium dark green theme
- Gold/yellow typography and accents
- Clean Bootstrap cards
- Smooth hover animations
- Responsive layouts
- Professional spacing and typography
- Clear investment summaries and statistics
- Intuitive navigation with a left sidebar and top navbar showing the logged-in investor's name
```

## Staff Module

### Staff Login

Only authenticated staff members can access the Investor Dashboard.

**Login Fields**

- Username
- Password

After successful login, redirect to **Staff Dashboard**.

---

## Staff Dashboard

The Staff Dashboard provides an overview of all registered investors and their investments.

### Dashboard Statistics

Display summary cards:

- Total Investors
- Total Active Investments
- Total Amount Invested
- Investments Maturing Soon

---

## Investor List

Display all investors in a Bootstrap responsive table.

| Name | Phone | Investment Package | Amount Invested | Investment Period | Maturity Date | Status | Action |
|------|-------|--------------------|-----------------|-------------------|---------------|--------|--------|
| John Doe | +44xxxx | Gold | £3000 | 12 Months | 01/06/2027 | Active | View |

Each row contains a **View** button.

---

## Investor Details

When a staff member clicks **View**, display:

### Personal Information

- Full Name
- Phone Number
- Email
- Address

### Investment Information

- Investment Package
- Amount Invested
- ROI (30%)
- Expected Profit
- Total at Maturity
- Investment Date
- Investment Period
- Maturity Date
- Investment Status

---

## Staff Permissions

Staff members can:

- Login
- View all investors
- View investor details
- View investment amounts
- View investment period
- View maturity date
- Search investors
- Filter investors by investment package or status

Staff members **cannot**:

- Register investors
- Edit investor information
- Delete investors
- Create investments
- Pay dividends
- Access Django Admin

---

## Staff Navigation

### Sidebar

- Dashboard
- Investors
- Logout

### Top Navbar

Display:

- Logged-in Staff Name
- Notifications
- Logout

---

## Backend

### Authentication

Use Django Authentication for staff users.

Protect all staff pages using:

```python
@login_required
@staff_member_required
```

or manually verify:

```python
if not request.user.is_staff:
    return redirect("staff_login")
```

---

## Staff URLs

```text
/staff/login/
/staff/dashboard/
/staff/investors/
/staff/investor/<id>/
/staff/logout/
```

---

## Dashboard Goal

Create a secure, responsive staff dashboard where authorized staff can log in and monitor all investors, including:

- Investor Name
- Investment Package
- Amount Invested
- Investment Period
- Maturity Date
- Investment Status

using a modern Bootstrap interface with a dark green theme and yellow accents.