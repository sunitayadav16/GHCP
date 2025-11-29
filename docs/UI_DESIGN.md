# UI Design Document
## NexBank - Next Generation Banking Application

**Document Version:** 1.0  
**Date Created:** November 19, 2025  
**Platform:** Streamlit (Web)  
**Status:** Draft

---

## 1. Design Overview

### 1.1 Design Philosophy
- **Clean & Minimalist:** Clutter-free interface focusing on essential banking functions
- **User-Centric:** Intuitive navigation for users of all technical levels
- **Accessible:** High contrast, readable fonts, keyboard navigation support
- **Responsive:** Adapts seamlessly to different screen sizes
- **Professional:** Trustworthy appearance suitable for financial application

### 1.2 Target Screen Sizes
- Desktop: 1920x1080 (primary)
- Laptop: 1366x768
- Tablet: 768x1024
- Mobile: 375x667

---

## 2. Color Palette

### 2.1 Primary Colors

| Color | Hex Code | Usage | RGB |
|-------|----------|-------|-----|
| Brand Blue | #0066CC | Primary buttons, headers, links | 0, 102, 204 |
| Brand Teal | #00A8A8 | Accents, hover states | 0, 168, 168 |
| Success Green | #28A745 | Deposits, success messages | 40, 167, 69 |
| Warning Orange | #FFC107 | Pending transactions, alerts | 255, 193, 7 |
| Error Red | #DC3545 | Withdrawals, error messages | 220, 53, 69 |

### 2.2 Neutral Colors

| Color | Hex Code | Usage | RGB |
|-------|----------|-------|-----|
| White | #FFFFFF | Backgrounds, cards | 255, 255, 255 |
| Light Gray | #F8F9FA | Secondary backgrounds | 248, 249, 250 |
| Medium Gray | #CED4DA | Borders, dividers | 206, 212, 218 |
| Dark Gray | #495057 | Secondary text | 73, 80, 87 |
| Black | #212529 | Primary text, headings | 33, 37, 41 |

### 2.3 Color Usage Guidelines
- **Success Operations:** Green (#28A745) for deposits, transfers received
- **Warning Operations:** Orange (#FFC107) for pending transactions
- **Negative Operations:** Red (#DC3545) for withdrawals, error states
- **Primary Actions:** Blue (#0066CC) for main buttons and navigation
- **Hover States:** Teal (#00A8A8) for interactive elements

---

## 3. Typography

### 3.1 Font Stack
```
Font Family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif
Primary Font: Segoe UI / System UI fonts
Fallback: Arial, sans-serif
```

### 3.2 Font Sizes & Weights

| Component | Size | Weight | Line Height | Usage |
|-----------|------|--------|------------|-------|
| Page Title (H1) | 32px | 700 Bold | 1.3 | Main page headings |
| Section Title (H2) | 24px | 600 SemiBold | 1.4 | Section headers |
| Subsection Title (H3) | 18px | 600 SemiBold | 1.5 | Subsection headers |
| Body Text | 14px | 400 Regular | 1.6 | Main content |
| Small Text | 12px | 400 Regular | 1.5 | Captions, hints |
| Button Text | 14px | 500 Medium | 1.2 | Button labels |
| Label Text | 13px | 500 Medium | 1.4 | Form labels |

### 3.3 Typography Examples
- **Headings:** Bold, professional, command attention
- **Body Text:** Clear, readable, comfortable for extended reading
- **Labels:** Medium weight, slightly smaller, guides user input
- **Hints:** Subtle, gray color, provides additional context

---

## 4. Spacing & Layout

### 4.1 Spacing Scale
```
xs:  4px
sm:  8px
md:  16px
lg:  24px
xl:  32px
2xl: 48px
3xl: 64px
```

### 4.2 Layout Grid
- Column Grid: 12 columns
- Gutter Width: 16px
- Container Max Width: 1400px
- Padding (Desktop): 24px
- Padding (Mobile): 16px

### 4.3 Card Spacing
- Padding: 24px
- Border Radius: 8px
- Box Shadow: 0 2px 8px rgba(0, 0, 0, 0.1)
- Margin Bottom: 16px

---

## 5. Component Design

### 5.1 Buttons

#### Primary Button
```
Style: Filled
Background: #0066CC (Brand Blue)
Text: White, 14px Medium
Padding: 12px 24px
Border Radius: 6px
Hover: #0052A3 (darker blue)
Active: #003D7A (even darker)
Disabled: #CCCCCC (light gray)
Cursor: pointer
```

#### Secondary Button
```
Style: Outlined
Border: 2px solid #0066CC
Background: Transparent
Text: #0066CC, 14px Medium
Padding: 10px 22px
Border Radius: 6px
Hover: Background #F0F7FF
Active: Background #E0EFFF
Disabled: Border #CCCCCC, Text #CCCCCC
```

#### Danger Button
```
Style: Filled
Background: #DC3545 (Error Red)
Text: White, 14px Medium
Padding: 12px 24px
Border Radius: 6px
Hover: #C82333 (darker red)
```

#### Success Button
```
Style: Filled
Background: #28A745 (Success Green)
Text: White, 14px Medium
Padding: 12px 24px
Border Radius: 6px
Hover: #218838 (darker green)
```

### 5.2 Input Fields

#### Text Input / Number Input
```
Background: #FFFFFF
Border: 1px solid #CED4DA
Border Radius: 6px
Padding: 10px 12px
Font Size: 14px
Height: 36px
Focus State:
  - Border: 2px solid #0066CC
  - Box Shadow: 0 0 0 3px rgba(0, 102, 204, 0.1)
Error State:
  - Border: 2px solid #DC3545
Disabled State:
  - Background: #F8F9FA
  - Text Color: #CCCCCC
```

#### Dropdown Select
```
Same as text input
Arrow Icon: #495057 (right side)
Dropdown List:
  - Background: #FFFFFF
  - Item Padding: 10px 12px
  - Hover: Background #F0F7FF
  - Selected: Background #0066CC, Text white
```

#### Date Picker
```
Same styling as text input
Calendar Widget:
  - Background: #FFFFFF
  - Day Cells: 40x40px
  - Current Day: Background #0066CC, Text white
  - Selected Day: Background #00A8A8
  - Hover Day: Background #E8F4F8
```

#### Text Area
```
Same as text input
Min Height: 80px
Resize: vertical
```

### 5.3 Cards

#### Account Summary Card
```
Background: #FFFFFF
Border: 1px solid #CED4DA
Border Radius: 8px
Padding: 20px
Box Shadow: 0 2px 8px rgba(0, 0, 0, 0.1)
Hover Shadow: 0 4px 12px rgba(0, 0, 0, 0.15)
Transition: 0.2s ease
Content:
  - Account Name: 18px SemiBold, #212529
  - Account Type: 12px Regular, #495057
  - Balance: 24px Bold, #0066CC
  - Status Badge: 12px Medium, with color indicator
```

#### Transaction Card
```
Same as account card
Content Layout:
  - Date/Time: 12px Regular, #495057
  - Type Badge: Colored based on transaction type
  - Description: 14px Regular, #212529
  - Amount: 14px SemiBold, colored by type
  - Running Balance: 12px Regular, #495057
```

### 5.4 Forms

#### Form Layout
```
Label:
  - Font: 13px Medium
  - Color: #212529
  - Margin Bottom: 4px
  - Required Asterisk: Red color

Input Field:
  - Margin Bottom: 16px

Help Text:
  - Font: 12px Regular
  - Color: #6C757D
  - Margin Top: 4px

Error Message:
  - Font: 12px Regular
  - Color: #DC3545
  - Margin Top: 4px
```

#### Form Sections
```
Divider: 2px solid #F8F9FA
Section Title: 16px SemiBold, #212529
Padding Between Sections: 24px
```

### 5.5 Tables

#### Transaction History Table
```
Header:
  - Background: #F8F9FA
  - Text: 13px Medium, #212529
  - Border Bottom: 2px solid #CED4DA
  - Padding: 12px

Body Rows:
  - Padding: 12px
  - Border Bottom: 1px solid #CED4DA
  - Hover Background: #F0F7FF
  - Text: 14px Regular, #212529

Columns:
  - Date: 12% width, center aligned
  - Type: 12% width, center aligned
  - Description: 30% width, left aligned
  - Amount: 15% width, right aligned
  - Balance: 15% width, right aligned

Pagination:
  - Margin Top: 16px
  - Centered
  - Button Spacing: 4px
```

### 5.6 Badges & Tags

#### Transaction Type Badge
```
Deposit: Background #D4EDDA, Text #155724
Withdrawal: Background #F8D7DA, Text #721C24
Transfer: Background #D1ECF1, Text #0C5460
Pending: Background #FFF3CD, Text #856404
```

#### Status Badge
```
Active: Background #D4EDDA, Text #155724
Inactive: Background #E2E3E5, Text #383D41
Pending: Background #FFF3CD, Text #856404
```

---

## 6. Page Layouts

### 6.1 Dashboard Layout Structure

```
┌─────────────────────────────────────────────────────┐
│ Header (Logo, User Info, Logout)                    │
├─────────────────────────────────────────────────────┤
│ Sidebar Navigation                                  │
├──────────────────┬──────────────────────────────────┤
│                  │ Main Content Area                │
│   Navigation     │                                  │
│   Menu           │ • Welcome Message                │
│                  │ • Account Summary Cards Grid     │
│   - Dashboard    │ • Quick Actions                  │
│   - Transactions │ • Transaction Form              │
│   - Reports      │ • Recent Transactions Preview   │
│   - Settings     │                                  │
│   - Logout       │                                  │
│                  │                                  │
└──────────────────┴──────────────────────────────────┘
```

### 6.2 Transactions Page Layout

```
┌─────────────────────────────────────────────────────┐
│ Header                                              │
├─────────────────────────────────────────────────────┤
│ Sidebar │ Main Content Area                         │
├─────────┼───────────────────────────────────────────┤
│         │ • Page Title: "Transaction History"       │
│         │ • Filter Bar                              │
│         │   - Transaction Type Filter               │
│         │   - Date Range Picker                     │
│         │   - Search Box                            │
│         │   - Apply & Clear Buttons                 │
│         │ • Transaction Table                       │
│         │   - Scrollable                            │
│         │   - Paginated                             │
│         │ • Monthly Summary Cards                   │
│         │                                            │
└─────────┴───────────────────────────────────────────┘
```

### 6.3 Reports Page Layout

```
┌─────────────────────────────────────────────────────┐
│ Header                                              │
├─────────────────────────────────────────────────────┤
│ Sidebar │ Main Content Area                         │
├─────────┼───────────────────────────────────────────┤
│         │ • Page Title: "Financial Reports"         │
│         │ • Month/Year Selector                     │
│         │ • Charts & Graphs                         │
│         │   - Monthly Income Chart                  │
│         │   - Monthly Expense Chart                 │
│         │   - Transaction Distribution Pie Chart    │
│         │ • Summary Statistics Cards                │
│         │   - Total Income                          │
│         │   - Total Expense                         │
│         │   - Net Balance                           │
│         │                                            │
└─────────┴───────────────────────────────────────────┘
```

---

## 7. User Interface Wireframes

### 7.1 Dashboard Page Wireframe

```
┌─────────────────────────────────────────────────────────┐
│  [Logo] NexBank          Welcome, John!  [Profile ▼]   │
├──────────┬────────────────────────────────────────────┤
│ Dashboard│ 📊 DASHBOARD                                 │
│ Txn      │                                             │
│ Reports  │ Your Accounts                              │
│ Settings │ ┌─────────────┐ ┌─────────────┐ ┌────────┐
│ Logout   │ │ Savings     │ │ Checking    │ │ Credit │
│          │ │ Acc#****123 │ │ Acc#****456 │ │ Card   │
│          │ │ $5,234.50   │ │ $12,450.75  │ │ $3,200 │
│          │ └─────────────┘ └─────────────┘ └────────┘
│          │
│          │ Quick Actions
│          │ [Deposit] [Withdraw] [Transfer]
│          │
│          │ New Transaction
│          │ ┌─────────────────────────────────────────┐
│          │ │ Type: [Deposit ▼]                       │
│          │ │ Account: [Savings ▼]                    │
│          │ │ Amount: [_____________]                 │
│          │ │ Date: [_______________]                 │
│          │ │ Description: [_____________________]     │
│          │ │ [Submit] [Clear]                        │
│          │ └─────────────────────────────────────────┘
│          │
│          │ Recent Transactions
│          │ ┌───────────────────────────────────┐
│          │ │ Date  │ Type    │ Amount │ Balance│
│          │ ├───────────────────────────────────┤
│          │ │ Today │ Deposit │ +500   │ 5234  │
│          │ │ 11/18 │ Transfer│ -1000  │ 4734  │
│          │ │ 11/17 │ Withdraw│ -200   │ 5734  │
│          │ └───────────────────────────────────┘
│          │ [View All]
└──────────┴────────────────────────────────────────────┘
```

### 7.2 Transactions Page Wireframe

```
┌─────────────────────────────────────────────────────────┐
│  [Logo] NexBank          Welcome, John!  [Profile ▼]   │
├──────────┬────────────────────────────────────────────┤
│ Dashboard│ 📋 TRANSACTION HISTORY                       │
│ Txn      │                                             │
│ Reports  │ Filters                                     │
│ Settings │ Type: [All ▼]  From: [__________]           │
│ Logout   │ To: [__________]  [Apply] [Clear]           │
│          │                                             │
│          │ Transaction History
│          │ ┌─────────────────────────────────────────┐
│          │ │ Date  │ Type    │ Desc      │ Amt│Balance│
│          │ ├─────────────────────────────────────────┤
│          │ │ 11/19 │ Deposit │ Salary    │+2000│5234  │
│          │ │ 11/18 │Transfer │ To Saving │-500 │3234  │
│          │ │ 11/17 │Withdraw │ ATM       │-100 │3734  │
│          │ │ 11/16 │Deposit  │ Refund    │+150 │3834  │
│          │ │ 11/15 │Withdraw │ Shopping  │-250 │3684  │
│          │ └─────────────────────────────────────────┘
│          │ [« Prev] [1] [2] [3] [Next »]
│          │
│          │ Monthly Summary
│          │ ┌──────────┐ ┌──────────┐ ┌──────────┐
│          │ │ Deposits │ │Withdrawals│ │Transfers│
│          │ │  +$2,650 │ │   -$350   │ │  -$500  │
│          │ └──────────┘ └──────────┘ └──────────┘
└──────────┴────────────────────────────────────────────┘
```

### 7.3 Login Page Wireframe

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│                    🏦 NexBank                           │
│              Next Generation Banking                    │
│                                                         │
│              ┌──────────────────────────┐               │
│              │ Login to Your Account     │               │
│              ├──────────────────────────┤               │
│              │                          │               │
│              │ Email:                   │               │
│              │ [____________________]   │               │
│              │                          │               │
│              │ Password:                │               │
│              │ [____________________]   │               │
│              │                          │               │
│              │ [Remember Me]            │               │
│              │                          │               │
│              │     [Login]              │               │
│              │                          │               │
│              │ Don't have account?      │               │
│              │ [Create Account]         │               │
│              │                          │               │
│              └──────────────────────────┘               │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 8. Responsive Design Guidelines

### 8.1 Desktop (1920px and above)
- Full sidebar navigation
- 3-column card grid for accounts
- Full-width tables with all columns visible
- Side-by-side form layouts

### 8.2 Laptop (1366px - 1919px)
- Full sidebar navigation
- 2-column card grid for accounts
- Full-width tables with horizontal scroll if needed
- Stacked form layouts

### 8.3 Tablet (768px - 1365px)
- Collapsible sidebar (hamburger menu)
- 2-column card grid for accounts
- Tables with horizontal scroll
- Single column form layouts
- Touch-friendly button sizes (44px minimum)

### 8.4 Mobile (375px - 767px)
- Collapsible sidebar (hamburger menu)
- 1-column card layout
- Simplified tables (collapse less important columns)
- Single column everything
- Touch-friendly spacing (16px minimum padding)
- Larger buttons and form fields

---

## 9. Interaction Design

### 9.1 Buttons & Clickable Elements

#### Hover States
```
Primary Button: Darkens by 10%
Secondary Button: Background tint appears
Buttons Scale: Subtle 1.02x scale
Links: Underline appears
```

#### Active/Pressed States
```
Buttons: Darker color + inset shadow
Links: Active color (#0052A3)
Navigation Items: Bold text + blue bar
```

#### Disabled States
```
Background: Light gray (#CCCCCC)
Text: Grayed out (#999999)
Cursor: not-allowed
No hover effect
```

### 9.2 Form Interactions

#### Input Focus
```
Border: Change to brand blue (#0066CC)
Box Shadow: Blue outline glow
Placeholder: Becomes transparent
Cursor: text
```

#### Form Validation
```
Valid: Green border + checkmark icon
Invalid: Red border + error message below
Required Field: Red asterisk on label
```

#### Dropdown Interactions
```
Click: Shows dropdown list
Hover: Item highlights
Select: Closes dropdown, shows selection
Search: Filters options if searchable
```

### 9.3 Navigation Interactions

#### Page Transitions
```
Fade In/Out: 200ms duration
No page reload animation
Smooth scroll to top on page change
Active indicator on current page
```

#### Sidebar Toggle
```
Slide In/Out: 300ms duration
Overlay on mobile
Full width on desktop
Smooth width transition on tablet
```

---

## 10. Visual Feedback

### 10.1 Success States
```
Icon: Green checkmark (✓)
Color: Green (#28A745)
Message: Positive confirmation text
Duration: 3-5 seconds auto-dismiss
Animation: Slide in from top
```

### 10.2 Error States
```
Icon: Red alert (⚠️)
Color: Red (#DC3545)
Message: Clear error description
Duration: Persistent until dismissed
Animation: Shake effect on input field
```

### 10.3 Loading States
```
Spinner: Rotating circle
Color: Brand blue (#0066CC)
Text: "Loading..." or "Processing..."
Disable Form: Prevent user input
Duration: Show until complete
```

### 10.4 Confirmation Dialogs
```
Title: Clear action description
Message: Explain consequences
Buttons: [Cancel] [Confirm]
Focus: Confirm button
Animation: Fade in
```

---

## 11. Accessibility Requirements

### 11.1 Color Contrast
- Minimum WCAG AA: 4.5:1 for text
- Minimum WCAG AAA: 7:1 for text
- Icons and graphics: 3:1 minimum

### 11.2 Typography
- Minimum font size: 12px (Streamlit default 14px)
- Maximum line length: 80 characters
- Line height: Minimum 1.5

### 11.3 Interactive Elements
- Minimum button size: 44x44px (touch-friendly)
- Minimum click target: 44x44px
- Focus indicators: Visible (2px outline)
- Keyboard navigation: Full support

### 11.4 Images & Icons
- All icons have alt text/labels
- Icons should not be used as sole indicator
- Use color + pattern/icon together

### 11.5 Forms
- Labels associated with inputs
- Required field indicators
- Error messages linked to fields
- Placeholder text not as label substitute

---

## 12. Streamlit Specific Styling

### 12.1 Streamlit Configuration

**`.streamlit/config.toml`**
```toml
[theme]
primaryColor = "#0066CC"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F8F9FA"
textColor = "#212529"
font = "sans serif"

[client]
showErrorDetails = true
toolbarMode = "developer"

[logger]
level = "info"
```

### 12.2 Custom CSS Usage

```python
# Inject custom styles
st.markdown("""
<style>
/* Custom button styling */
.stButton > button {
    width: 100%;
    border-radius: 6px;
    font-weight: 500;
    padding: 12px 24px;
    border: none;
    cursor: pointer;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 102, 204, 0.15);
}

/* Card styling */
.card {
    background: white;
    border: 1px solid #CED4DA;
    border-radius: 8px;
    padding: 20px;
    margin-bottom: 16px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

/* Metric styling */
.stMetric {
    background: #F8F9FA;
    border-radius: 8px;
    padding: 16px;
}
</style>
""", unsafe_allow_html=True)
```

### 12.3 Streamlit Components to Use
- `st.metric()` - Display KPIs
- `st.columns()` - Layout cards
- `st.expander()` - Collapsible sections
- `st.form()` - Transaction forms
- `st.dataframe()` - Transaction table
- `st.write()` - Text content
- `st.info()` / `st.success()` / `st.error()` - Messages
- `st.chart_line()` - Charts for reports

---

## 13. Component Library

### 13.1 Account Summary Card Component
```python
def account_card(account_name, account_type, balance, status):
    """Display account summary card"""
    with st.container():
        col1, col2 = st.columns([3, 1])
        with col1:
            st.subheader(account_name)
            st.caption(account_type)
        with col2:
            st.metric("Balance", f"${balance:,.2f}")
        st.caption(f"Status: {status}")
```

### 13.2 Transaction Form Component
```python
def transaction_form():
    """Display transaction form"""
    with st.form("transaction_form"):
        tx_type = st.selectbox("Transaction Type", 
                               ["Deposit", "Withdrawal", "Transfer"])
        account = st.selectbox("Account", accounts)
        amount = st.number_input("Amount", min_value=0.01)
        tx_date = st.date_input("Date")
        description = st.text_area("Description")
        submitted = st.form_submit_button("Submit")
        return submitted, {...}
```

### 13.3 Transaction History Table Component
```python
def transaction_table(transactions):
    """Display transaction history"""
    df = pd.DataFrame(transactions)
    st.dataframe(
        df,
        column_config={
            "date": st.column_config.DateColumn("Date"),
            "type": st.column_config.TextColumn("Type"),
            "amount": st.column_config.NumberColumn("Amount", 
                                                     format="$%,.2f"),
            "balance": st.column_config.NumberColumn("Balance", 
                                                      format="$%,.2f")
        },
        hide_index=True,
        use_container_width=True
    )
```

---

## 14. Design Tokens Summary

### 14.1 Token Map
```yaml
Colors:
  primary: #0066CC
  secondary: #00A8A8
  success: #28A745
  warning: #FFC107
  error: #DC3545
  bg_primary: #FFFFFF
  bg_secondary: #F8F9FA
  text_primary: #212529
  text_secondary: #495057

Spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px

Typography:
  h1: 32px bold
  h2: 24px semibold
  h3: 18px semibold
  body: 14px regular
  small: 12px regular

Shadows:
  sm: 0 2px 8px rgba(0,0,0,0.1)
  md: 0 4px 12px rgba(0,0,0,0.15)
  lg: 0 8px 24px rgba(0,0,0,0.2)

Border Radius:
  sm: 4px
  md: 6px
  lg: 8px

Transitions:
  fast: 100ms
  normal: 200ms
  slow: 300ms
```

---

## 15. Design Checklist

### Before Development
- [ ] All pages designed and approved
- [ ] Component specifications documented
- [ ] Color palette finalized
- [ ] Typography defined
- [ ] Spacing system established
- [ ] Responsive breakpoints defined

### During Development
- [ ] Components match design specs
- [ ] Responsive design implemented
- [ ] Accessibility standards met
- [ ] Color contrast verified
- [ ] Keyboard navigation tested
- [ ] Touch targets sized correctly (44x44px)

### Quality Assurance
- [ ] All pages tested on mobile/tablet/desktop
- [ ] Form validation messages clear
- [ ] Loading states implemented
- [ ] Error states properly styled
- [ ] Success messages visible
- [ ] Navigation intuitive
- [ ] No broken layouts
- [ ] Performance acceptable

---

## 16. Design Handoff Notes

### For Frontend Developers
1. Use the Streamlit config for basic theming
2. Implement custom CSS only where Streamlit components are insufficient
3. Follow the spacing scale for consistency
4. Use color tokens defined in section 14.1
5. Ensure minimum touch target size of 44x44px
6. Test responsive design at all breakpoints
7. Implement loading states for all async operations
8. Show clear error messages for failed operations

### Component Implementation Priority
1. **Priority 1:** Login page, Dashboard, Account cards
2. **Priority 2:** Transaction form, Transaction table
3. **Priority 3:** Filters, Reports page
4. **Priority 4:** Charts, Advanced features

---

**End of Document**
