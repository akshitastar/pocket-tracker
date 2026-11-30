import streamlit as st
from datetime import date

st.set_page_config(page_title="Pocket Tracker", page_icon="💳", layout="wide")

# ---------------- STYLE (CSS) ----------------
# This only controls colours and boldness. It is not Python logic.
st.markdown("""
<style>
/* ===== PAGE: light background, dark bold text ===== */
.stApp{background:#F8FAFC}
.block-container{padding-top:2rem}
[data-testid="stHeader"]{background:#F8FAFC!important}
[data-testid="stHeader"] *{color:#0F172A!important}
h1,h2,h3,h4,
[data-testid="stMain"] p,[data-testid="stMain"] li,
[data-testid="stMain"] span,[data-testid="stMain"] label{
    color:#0F172A!important;font-weight:700!important}
h1,h2,h3,h4{font-weight:800!important}
[data-testid="stCaptionContainer"] *{
    color:#334155!important;font-weight:600!important;opacity:1!important}
hr{border-color:#CBD5E1!important}
[data-testid="stVerticalBlockBorderWrapper"]{border-color:#CBD5E1!important}

/* ===== CARDS: white box, dark text ===== */
.stApp [data-testid="stMetric"],[data-testid="stForm"]{
    background:white;border:1px solid #CBD5E1;border-radius:14px;padding:16px}
.stApp [data-testid="stMetricLabel"] *{color:#334155!important;font-weight:700!important}
.stApp [data-testid="stMetricValue"] *{color:#0F172A!important;font-weight:800!important}

/* ===== SIDEBAR: navy background, white bold text ===== */
.stApp [data-testid="stSidebar"]{background:#0F172A!important}
.stApp [data-testid="stSidebar"] *{color:#fff!important;font-weight:700!important}
.stApp [data-testid="stSidebar"] [data-testid="stMetric"]{
    background:#1E293B!important;border:1px solid #0D9488!important}
.stApp [data-testid="stSidebar"] [data-testid="stMetricLabel"] *{color:#CBD5E1!important}
.stApp [data-testid="stSidebar"] [data-testid="stMetricValue"] *{color:#fff!important}

/* ===== INPUT BOXES (amount, description, dropdowns, date): navy box, white text ===== */
.stApp [data-baseweb="input"],.stApp [data-baseweb="textarea"],
.stApp [data-baseweb="select"]>div{
    background:#0F172A!important;border:1px solid #0D9488!important;border-radius:8px}
.stApp [data-baseweb="base-input"]{background:#0F172A!important}
.stApp .stTextInput input,.stApp .stNumberInput input,.stApp .stDateInput input,
.stApp .stTextArea textarea,.stApp .stSelectbox input{
    background:#0F172A!important;color:#fff!important;
    -webkit-text-fill-color:#fff!important;font-weight:700!important}
.stApp input::placeholder,.stApp textarea::placeholder{
    color:#CBD5E1!important;-webkit-text-fill-color:#CBD5E1!important;opacity:1}
.stApp .stNumberInput button{background:#1E293B!important}
.stApp .stNumberInput button *{color:#fff!important;fill:#fff!important}
.stApp [data-baseweb="select"] *{
    color:#fff!important;-webkit-text-fill-color:#fff!important;font-weight:700!important}
.stApp [data-baseweb="select"] svg{fill:#fff!important}

/* Date box: whole field navy, date text white (the label above it stays dark) */
.stApp [data-testid*="DateInput"] *,.stApp [class*="stDateInput"] *,
.stApp [data-baseweb="datepicker"] *{
    background-color:#0F172A!important;color:#fff!important;
    -webkit-text-fill-color:#fff!important;font-weight:700!important;
    border-radius:8px}
.stApp [data-testid*="DateInput"] svg,.stApp [class*="stDateInput"] svg,
.stApp [data-baseweb="datepicker"] svg{fill:#fff!important}
.stApp [data-testid*="DateInput"] [data-testid="stWidgetLabel"],
.stApp [data-testid*="DateInput"] [data-testid="stWidgetLabel"] *,
.stApp [class*="stDateInput"] [data-testid="stWidgetLabel"],
.stApp [class*="stDateInput"] [data-testid="stWidgetLabel"] *{
    background-color:transparent!important;color:#0F172A!important;
    -webkit-text-fill-color:#0F172A!important}

/* ===== BUTTONS: teal with white text ===== */
.stApp .stButton>button,.stApp [data-testid="stFormSubmitButton"] button{
    background:#0D9488!important;border:0!important;border-radius:10px}
.stApp .stButton>button:hover,.stApp [data-testid="stFormSubmitButton"] button:hover{
    background:#0F766E!important}
.stApp .stButton *,.stApp [data-testid="stFormSubmitButton"] *{
    color:#fff!important;font-weight:800!important}

/* ===== MESSAGE BOXES (success / warning / info): navy box, white text ===== */
.stApp [data-testid="stAlert"],.stApp [data-testid="stAlertContainer"]{
    background:#0F172A!important;border-radius:10px}
.stApp [data-testid="stAlert"] *{color:#fff!important;font-weight:700!important}

/* ===== DROPDOWN LIST + CALENDAR POP-UP: navy background, white text ===== */
body [data-baseweb="popover"],body [data-baseweb="popover"] ul,
body [data-baseweb="menu"],body [data-baseweb="calendar"],
body [data-baseweb="datepicker"]{background:#0F172A!important}
body [data-baseweb="popover"] *{
    color:#fff!important;-webkit-text-fill-color:#fff!important;font-weight:700!important}
body [data-baseweb="popover"] svg{fill:#fff!important}
body [data-baseweb="calendar"] [data-baseweb="select"]>div{background:#1E293B!important}
body [data-baseweb="popover"] li:hover,body [data-baseweb="popover"] [role="option"]:hover,
body [data-baseweb="popover"] [aria-selected="true"],
body [data-baseweb="calendar"] [role="gridcell"]:hover{
    background:#0D9488!important;border-radius:8px}
</style>
""", unsafe_allow_html=True)


# ---------------- CLASSES (OOP) ----------------

# Each expense is an object that stores its own details
class Expense:
    def __init__(self, number, amount, category, day, payment, note):
        self.number = number
        self.amount = amount
        self.category = category
        self.day = day
        self.payment = payment
        self.note = note


# This class stores all expenses and does the calculations
class ExpenseTracker:
    def __init__(self):
        self.expenses = []      # list of Expense objects
        self.next_number = 1    # number given to the next expense

    def add(self, amount, category, day, payment, note):
        item = Expense(self.next_number, amount, category, day, payment, note)
        self.expenses.append(item)
        self.next_number = self.next_number + 1

    def delete(self, number):
        for item in self.expenses:
            if item.number == number:
                self.expenses.remove(item)
                return

    def total(self):
        result = 0
        for item in self.expenses:
            result = result + item.amount
        return result

    def category_total(self, category):
        result = 0
        for item in self.expenses:
            if item.category == category:
                result = result + item.amount
        return result

    def month_total(self, month, year):
        result = 0
        for item in self.expenses:
            if item.day.month == month and item.day.year == year:
                result = result + item.amount
        return result


# ---------------- FUNCTION ----------------

# Shows a progress bar and a line of text (used in many places)
def show_progress(spent, limit):
    ratio = spent / limit
    if ratio > 1:
        ratio = 1
    st.progress(ratio)
    st.write(f"₹{spent:,.2f} spent out of ₹{limit:,.2f}")


# ---------------- SESSION DATA ----------------
# Streamlit reruns the file on every click, so we keep data in session_state.
if "tracker" not in st.session_state:
    st.session_state.tracker = ExpenseTracker()
if "monthly_budget" not in st.session_state:
    st.session_state.monthly_budget = 10000.0
if "category_budgets" not in st.session_state:
    st.session_state.category_budgets = {}
if "savings_goal" not in st.session_state:
    st.session_state.savings_goal = 5000.0
if "saved_amount" not in st.session_state:
    st.session_state.saved_amount = 0.0

tracker = st.session_state.tracker
categories = ["Food", "Transport", "Shopping", "Education",
              "Entertainment", "Bills", "Health", "Other"]
payments = ["UPI", "Cash", "Debit Card", "Credit Card", "Net Banking", "Other"]
today = date.today()
month_spend = tracker.month_total(today.month, today.year)


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("💳 Pocket Tracker")
    st.caption("Your money. Your control.")
    page = st.radio("NAVIGATION", ["Dashboard", "Add Expense",
                                   "Expense History", "Budget Planner",
                                   "Insights"])
    st.divider()
    st.metric("This Month", f"₹{month_spend:,.2f}")


# ---------------- DASHBOARD ----------------
if page == "Dashboard":
    st.title("Welcome to Pocket Tracker 👋")
    st.write("A simple and smarter way to manage your money.")
    a, b, c = st.columns(3)
    a.metric("Total Expenses", f"₹{tracker.total():,.2f}")
    b.metric("Monthly Spending", f"₹{month_spend:,.2f}")
    remaining = st.session_state.monthly_budget - month_spend
    c.metric("Budget Remaining", f"₹{remaining:,.2f}")

    st.subheader("Monthly Budget")
    budget = st.session_state.monthly_budget
    if budget > 0:
        show_progress(month_spend, budget)
        if month_spend > budget:
            st.warning("You have exceeded your monthly budget.")
        elif month_spend >= budget * 0.8:
            st.warning("You are close to your budget limit.")
        else:
            st.success("You are within your budget.")

    st.subheader("Recent Transactions")
    for item in reversed(tracker.expenses[-5:]):
        st.write(f"**{item.category}** — ₹{item.amount:,.2f}")
        st.caption(f"{item.day:%d %b %Y} | {item.note or 'No description'}")
        st.divider()
    if len(tracker.expenses) == 0:
        st.info("No expenses yet. Add your first expense!")


# ---------------- ADD EXPENSE ----------------
elif page == "Add Expense":
    st.title("➕ Add New Expense")
    with st.form("expense_form"):
        amount = st.number_input("Amount (₹)", min_value=0.01, step=10.0)
        category = st.selectbox("Category", categories)
        day = st.date_input("Expense Date", value=today)
        payment = st.selectbox("Payment Method", payments)
        note = st.text_input("Description", placeholder="Example: Lunch with friends")
        submit = st.form_submit_button("Add Expense", use_container_width=True)

    if submit:
        tracker.add(amount, category, day, payment, note)
        st.success("Expense added successfully!")
        st.balloons()


# ---------------- EXPENSE HISTORY ----------------
elif page == "Expense History":
    st.title("📋 Expense History")
    if len(tracker.expenses) > 0:
        search = st.text_input("Search description or category").lower()
        chosen = st.selectbox("Filter by Category", ["All"] + categories)

        # Keep only the expenses that match the search and filter
        shown = []
        for item in tracker.expenses:
            match = search in item.note.lower() or search in item.category.lower()
            if chosen != "All" and item.category != chosen:
                match = False
            if match:
                shown.append(item)

        st.write(f"Showing {len(shown)} transactions")
        for item in reversed(shown):
            with st.container(border=True):
                left, middle, right = st.columns([3, 2, 1])
                left.write(f"**{item.category}**")
                left.caption(item.note or "No description")
                left.caption(item.day.strftime("%d %B %Y"))
                middle.write(f"**₹{item.amount:,.2f}**")
                middle.caption(item.payment)
                if right.button("Delete", key=f"delete_{item.number}"):
                    tracker.delete(item.number)
                    st.rerun()
    else:
        st.info("Your expense history is empty.")


# ---------------- BUDGET PLANNER ----------------
elif page == "Budget Planner":
    st.title("🎯 Budget Planner")
    new_budget = st.number_input("Monthly Budget (₹)", min_value=0.0,
                                 value=float(st.session_state.monthly_budget),
                                 step=500.0)
    if st.button("Save Monthly Budget"):
        st.session_state.monthly_budget = new_budget
        st.success("Monthly budget updated!")

    st.divider()
    chosen = st.selectbox("Choose Category", categories)
    old_limit = 0.0
    if chosen in st.session_state.category_budgets:
        old_limit = st.session_state.category_budgets[chosen]
    limit = st.number_input("Category Budget (₹)", min_value=0.0,
                            value=float(old_limit), step=100.0)
    if st.button("Save Category Budget"):
        st.session_state.category_budgets[chosen] = limit
        st.success("Category budget saved!")

    st.subheader("Category Budget Overview")
    for category in categories:
        if category in st.session_state.category_budgets:
            limit = st.session_state.category_budgets[category]
            if limit > 0:
                spent = tracker.category_total(category)
                st.write(f"**{category}**")
                show_progress(spent, limit)
                if spent > limit:
                    st.warning(f"{category} budget exceeded!")


# ---------------- INSIGHTS ----------------
elif page == "Insights":
    st.title("📊 Spending Insights")
    if len(tracker.expenses) > 0:
        # Total spent in each category
        category_data = {}
        for name in categories:
            amount = tracker.category_total(name)
            if amount > 0:
                category_data[name] = amount
        st.subheader("Category-wise Spending")
        st.bar_chart(category_data)

        # Total spent in each month
        monthly_data = {}
        for item in tracker.expenses:
            name = item.day.strftime("%b %Y")
            if name in monthly_data:
                monthly_data[name] = monthly_data[name] + item.amount
            else:
                monthly_data[name] = item.amount
        st.subheader("Monthly Spending")
        st.bar_chart(monthly_data)

        st.divider()
        st.subheader("Savings Goal")
        goal = st.number_input("Savings Target (₹)", min_value=0.0,
                               value=float(st.session_state.savings_goal),
                               step=500.0)
        saved = st.number_input("Amount Saved (₹)", min_value=0.0,
                                value=float(st.session_state.saved_amount),
                                step=100.0)
        if st.button("Update Savings"):
            st.session_state.savings_goal = goal
            st.session_state.saved_amount = saved
            st.success("Savings updated!")

        if goal > 0:
            ratio = saved / goal
            if ratio > 1:
                ratio = 1
            st.progress(ratio)
            st.write(f"₹{saved:,.2f} saved out of ₹{goal:,.2f}")
            left_to_save = goal - saved
            if left_to_save < 0:
                left_to_save = 0
            st.metric("Amount Left to Save", f"₹{left_to_save:,.2f}")

        # Find the category with the highest spending
        biggest = ""
        biggest_amount = 0
        for name in category_data:
            if category_data[name] > biggest_amount:
                biggest_amount = category_data[name]
                biggest = name
        st.info(f"Your highest spending category is **{biggest}**.")
        st.write(f"Total recorded spending: ₹{tracker.total():,.2f}")
    else:
        st.info("Add expenses first to see your insights.")

st.divider()
st.caption("Pocket Tracker | Smart spending starts here.")

