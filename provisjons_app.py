import streamlit as st
from datetime import date, timedelta
from calendar import monthrange
import requests
import pandas as pd

# Configure the page
st.set_page_config(
    page_title="Experis Lønnskalkulator",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Professional CSS styling - Dark mode optimized
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Hide Streamlit branding */
    header {visibility: hidden;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    div[data-testid="stToolbar"] {visibility: hidden;}

    /* Main container styling */
    .main > div {
        padding-top: 1rem;
        max-width: 1200px;
        margin: 0 auto;
    }

    /* Custom header */
    .main-header {
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
        padding: 2rem 2.5rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 40px rgba(59, 130, 246, 0.3);
    }

    .main-header h1 {
        color: #ffffff;
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        font-size: 2.2rem;
        margin: 0;
        letter-spacing: -0.5px;
    }

    .main-header p {
        color: rgba(255, 255, 255, 0.9);
        font-family: 'Inter', sans-serif;
        font-size: 1rem;
        margin: 0.5rem 0 0 0;
        font-weight: 400;
    }

    .header-logo {
        display: flex;
        align-items: center;
        gap: 1rem;
    }

    .header-logo img {
        height: 45px;
        filter: brightness(0) invert(1);
    }

    /* Input field styling */
    /* Style the wrapper (input + step buttons), not the inner input */
    [data-testid="stNumberInputContainer"] {
        border-radius: 8px;
        border: 2px solid rgba(255, 255, 255, 0.2) !important;
        background: rgba(15, 23, 42, 0.6) !important;
        transition: all 0.2s ease;
    }

    [data-testid="stNumberInputContainer"]:focus-within {
        border-color: #3b82f6 !important;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.3);
    }

    .stNumberInput input {
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        background: transparent !important;
        color: #e2e8f0 !important;
    }

    .stNumberInput label {
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        color: #cbd5e1 !important;
        font-size: 0.9rem;
    }

    /* Button styling */
    .stButton button {
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        font-size: 0.95rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.4);
        width: 100%;
    }

    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(59, 130, 246, 0.5);
        background: linear-gradient(135deg, #60a5fa 0%, #3b82f6 100%) !important;
    }

    .stButton button:active {
        transform: translateY(0);
    }

    /* Metric cards - dark mode */
    .metric-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin-bottom: 1.5rem;
    }

    .metric-card {
        background: rgba(15, 23, 42, 0.8);
        padding: 1.25rem;
        border-radius: 10px;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }

    .metric-card.highlight {
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
        border: none;
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.4);
    }

    .metric-card.highlight .metric-label,
    .metric-card.highlight .metric-value {
        color: #ffffff;
    }

    .metric-label {
        font-family: 'Inter', sans-serif;
        font-size: 0.8rem;
        font-weight: 500;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.5rem;
    }

    .metric-value {
        font-family: 'Inter', sans-serif;
        font-size: 1.5rem;
        font-weight: 700;
        color: #f1f5f9;
    }

    /* Dataframe/Table styling - dark mode */
    .stDataFrame {
        font-family: 'Inter', sans-serif;
    }

    [data-testid="stDataFrame"] > div {
        background: rgba(15, 23, 42, 0.6) !important;
        border-radius: 8px;
    }

    /* Info box - dark mode */
    .info-box {
        background: rgba(15, 23, 42, 0.7);
        padding: 1rem;
        border-radius: 8px;
        margin-top: 1rem;
        border: 1px solid rgba(59, 130, 246, 0.3);
    }

    .info-box p {
        margin: 0;
        color: #94a3b8;
        font-size: 0.9rem;
    }

    /* Small toggle buttons in section headers (the only buttons inside nested columns) */
    [data-testid="stHorizontalBlock"] [data-testid="stHorizontalBlock"] .stButton button {
        background: rgba(59, 130, 246, 0.2) !important;
        box-shadow: none !important;
        color: #60a5fa !important;
        font-size: 0.75rem !important;
        font-weight: 600 !important;
        border-radius: 6px !important;
        min-height: 0 !important;
        height: auto !important;
        line-height: 1 !important;
        width: auto !important;
        padding: 0.25rem 0.6rem !important;
    }

    [data-testid="stHorizontalBlock"] [data-testid="stHorizontalBlock"] .stButton button p {
        font-size: inherit !important;
    }

    /* Header titles next to a toggle must stay on one line, or the inputs below shift */
    [data-testid="stHorizontalBlock"] [data-testid="stHorizontalBlock"] h3 {
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    [data-testid="stHorizontalBlock"] [data-testid="stHorizontalBlock"] .stButton {
        display: flex;
        justify-content: flex-end;
    }

    [data-testid="stHorizontalBlock"] [data-testid="stHorizontalBlock"] .stButton button:hover {
        background: rgba(59, 130, 246, 0.3) !important;
        transform: none !important;
        box-shadow: none !important;
    }


    </style>
    """,
    unsafe_allow_html=True,
)


# Roller som reduserer normtiden for provisjon. Ingen roller = vanlig konsulent.
ROLE_KONSULENT = "Konsulent"
ROLE_FAGLEDER = "Fagleder"
ROLE_TEAMLEDER = "Teamleder"
ROLE_FAGPRAKSISLEDER = "Fagpraksisleder"
# Trekk i normtiden i prosentpoeng; summeres ved flere roller
NORM_REDUCTION = {ROLE_FAGLEDER: 20, ROLE_TEAMLEDER: 20, ROLE_FAGPRAKSISLEDER: 10}

MONTH_NAMES = ["", "januar", "februar", "mars", "april", "mai", "juni", "juli",
               "august", "september", "oktober", "november", "desember"]


def get_norm_factor(roles):
    return (100 - sum(NORM_REDUCTION[role] for role in roles)) / 100


class SalaryCalculator:
    P0 = 0.05
    P1 = 0.15
    P2 = 0.35
    T1 = 0.83
    T2 = 0.96

    @staticmethod
    def calculate_commission(hourly_rate, norm_hours, billing_rate,
                             roles=()):
        """billing_rate er fakturerte timer i % av full normtid."""
        # Samme fakturerte timer delt på (eventuelt redusert) normtid
        norm_factor = get_norm_factor(roles)
        billing_rate = billing_rate / 100 / norm_factor
        adjusted_norm_hours = norm_hours * norm_factor
        t1, t2 = SalaryCalculator.T1, SalaryCalculator.T2
        if billing_rate < t1:
            return 0
        elif billing_rate < t2:
            return hourly_rate * adjusted_norm_hours * (
                (billing_rate - t1) * SalaryCalculator.P1 +
                t1 * SalaryCalculator.P0
            )
        else:
            return hourly_rate * adjusted_norm_hours * (
                (billing_rate - t2) * SalaryCalculator.P2 +
                (t2 - t1) * SalaryCalculator.P1 +
                t1 * SalaryCalculator.P0
            )

    
    @staticmethod
    def get_commission_period(year, month):
        """Provisjon utbetalt i en måned gjelder timene i måneden før."""
        return (year, month - 1) if month > 1 else (year - 1, 12)

    @staticmethod
    def get_easter_sunday(year):
        """Første påskedag (anonym gregoriansk algoritme)."""
        a = year % 19
        b, c = divmod(year, 100)
        d, e = divmod(b, 4)
        f = (b + 8) // 25
        g = (b - f + 1) // 3
        h = (19 * a + b - d - g + 15) % 30
        i, k = divmod(c, 4)
        l = (32 + 2 * e + 2 * i - h - k) % 7
        m = (a + 11 * h + 22 * l) // 451
        month, day = divmod(h + l - 7 * m + 114, 31)
        return date(year, month, day + 1)

    @staticmethod
    def get_holidays(year):
        """Norske helligdager som kan falle på en hverdag."""
        easter = SalaryCalculator.get_easter_sunday(year)
        return {
            date(year, 1, 1),                   # Første nyttårsdag
            easter - timedelta(days=3),         # Skjærtorsdag
            easter - timedelta(days=2),         # Langfredag
            easter + timedelta(days=1),         # Andre påskedag
            date(year, 5, 1),                   # Arbeidernes dag
            date(year, 5, 17),                  # Grunnlovsdag
            easter + timedelta(days=39),        # Kristi himmelfartsdag
            easter + timedelta(days=50),        # Andre pinsedag
            date(year, 12, 25),                 # Første juledag
            date(year, 12, 26),                 # Andre juledag
        }

    @staticmethod
    def get_work_hours(year, month, vacation_days=0):
        """Normtid for måneden, minus feriedager (sykdom trekkes ikke fra)."""
        holidays = SalaryCalculator.get_holidays(year)
        workdays = sum(1 for day in (date(year, month, day)
                    for day in range(1, monthrange(year, month)[1] + 1))
                    if day.weekday() < 5 and day not in holidays)
        return max(workdays - vacation_days, 0) * 7.5

def fetch_tax_data(salary, year, tabell_nr):
    try:
        salary = int(round(salary))
        url = f"https://trekktabell.formueinntekt.skatt.skatteetaten.no/api/trekktabell/beregn?tabell={tabell_nr}&inntektstype=Lonn&periode=PERIODE_1_MAANED&bruttoloenn={salary}&visHeleTabellen=false&iaar={year}&hentHeleTabellen=false"
        #https://trekktabell.formueinntekt.skatt.skatteetaten.no/api/trekktabell/beregn?tabell=8100&inntektstype=LONN&periode=PERIODE_1_MAANED&bruttoloenn=87&iaar=2025
        response = requests.get(url)
        tax_amount = float(response.text)
        return {
            'tax': tax_amount,
            'tax_percentage': (tax_amount / salary * 100)
        }
    except Exception as e:
        st.error(f"Error fetching tax data: {str(e)}")
        return None

def header_with_toggle(title, state_key, labels, help_text):
    """Seksjonsoverskrift med liten knapp som bytter mellom labels[0] og labels[1]."""
    if state_key not in st.session_state:
        st.session_state[state_key] = False
    header_col, toggle_col = st.columns([5, 1], vertical_alignment="center")
    with header_col:
        st.markdown(f"### {title}")
    with toggle_col:
        if st.button(labels[st.session_state[state_key]], key=f"{state_key}_toggle",
                     help=help_text):
            st.session_state[state_key] = not st.session_state[state_key]
            st.rerun()
    return st.session_state[state_key]


def main():
    # Professional header
    st.markdown(
        """
        <div class="main-header">
            <div class="header-logo">
                <img src="https://logosandtypes.com/wp-content/uploads/2023/04/experis.svg" alt="Experis">
            </div>
            <h1>Lønnskalkulator</h1>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Input sections in cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('### 📅 Periode', unsafe_allow_html=True)
        year = st.number_input("År", min_value=2020, max_value=2030,
                             value=date.today().year, key="year")
        month = st.number_input("Utbetalingsmåned", min_value=1, max_value=12,
                              value=date.today().month, key="month",
                              help="Måneden lønnen utbetales. Provisjonen beregnes "
                                   "av timene i måneden før.")
        comm_year, comm_month = SalaryCalculator.get_commission_period(year, month)
        tabell_nr = st.number_input("Skattetabell", min_value=0, value=8010,
                                   help="Tabellnummer fra Skatteetaten")
        roles = st.multiselect("Roller", list(NORM_REDUCTION), key="roles",
                               placeholder=ROLE_KONSULENT,
                               help="Trekk i normtiden for provisjon: "
                                    + ", ".join(f"{r} {p} %" for r, p in NORM_REDUCTION.items())
                                    + ". Trekkene summeres ved flere roller.")
        # Captions nederst, så feltene står på linje med de andre kolonnene
        st.caption(f"⏱️ Provisjon basert på timer i {MONTH_NAMES[comm_month]} {comm_year}")
        if roles:
            st.caption(f"📉 Normtid: {get_norm_factor(roles):.0%} • "
                       f"Terskler: {SalaryCalculator.T1:.0%} / {SalaryCalculator.T2:.0%}")
        else:
            st.caption(f"Terskler: {SalaryCalculator.T1:.0%} / {SalaryCalculator.T2:.0%}")

    with col2:
        is_yearly = header_with_toggle("💰 Inntekt", "is_yearly", ("Mnd", "Årlig"),
                                       "Klikk for å bytte mellom månedlig og årlig")
        if not is_yearly:
            base_salary = st.number_input("Månedslønn (NOK)", min_value=0,
                                        value=62500, key="salary",
                                        help="Din faste månedslønn før skatt")
        else:
            yearly_salary = st.number_input("Årslønn (NOK)", min_value=0,
                                          value=750000, key="yearly_salary",
                                          help="Din faste årslønn før skatt")
            base_salary = yearly_salary / 12
        hourly_rate = st.number_input("Timespris (NOK)", min_value=0,
                                    value=1250, key="hourly",
                                    help="Din fakturerbare timepris")
        bonus = st.number_input("Bonus (NOK)", min_value=0, value=0, key="bonus",
                               help="Eventuell bonus denne måneden")
        vacation_days = st.number_input("Feriedager", min_value=0, max_value=23,
                                        value=0, key="vacation_days",
                                        help=f"Feriedager i {MONTH_NAMES[comm_month]}. "
                                             "Trekkes fra normtiden, sykdom gjør ikke det.")
        if is_yearly:
            st.caption(f"📅 Månedslønn: {base_salary:,.0f} kr")

    with col3:
        billing_as_hours = header_with_toggle("📊 Fakturering", "billing_as_hours",
                                              ("%", "Timer"),
                                              "Klikk for å bytte mellom faktureringsgrad og timer")
        work_hours = SalaryCalculator.get_work_hours(comm_year, comm_month, vacation_days)
        if billing_as_hours:
            billed_hours = st.number_input("Fakturerte timer (F-tid)", min_value=0.0,
                                         value=150.0, step=0.5, key="billed_hours",
                                         help="Fakturerbare timer i måneden, inkl. provisjonsgivende internt")
            billing_rate = billed_hours / work_hours * 100 if work_hours else 0.0
        else:
            billing_rate = st.number_input("Faktureringsgrad (%)", min_value=0.0,
                                         value=100.0, step=0.1, key="billing",
                                         help="Prosentandel av arbeidstiden som er fakturerbar")
        tax_rate = st.number_input("Trekksats lønn (%)",
                                min_value=0, max_value=100,
                                value=46, step=1, key="tax",
                                help="Skatteprosent for grunnlønn")
        commission_tax_rate = st.number_input("Marginalskatt provisjon (%)",
                                            min_value=0, max_value=100,
                                            value=46, step=1, key="comm_tax",
                                            help="Skatteprosent for provisjon")
        if billing_as_hours:
            st.caption(f"Faktureringsgrad: {billing_rate:.1f} % av {work_hours:.1f} t")

    # Action buttons - full width
    st.markdown("<br>", unsafe_allow_html=True)
    btn_col1, btn_col2 = st.columns(2)

    with btn_col1:
        manual_calc = st.button("📱 Kalkuler med manuell skatt", use_container_width=True)

    with btn_col2:
        api_calc = st.button("🏛️ Kalkuler med Skatteetaten", use_container_width=True)

    if manual_calc:
        calculate_salary(year, month, hourly_rate, billing_rate,
                       base_salary, bonus, commission_tax_rate,
                       tax_rate, roles=roles, vacation_days=vacation_days)

    if api_calc:
        tax_data = fetch_tax_data(base_salary, year, tabell_nr)
        if tax_data:
            calculate_salary(year, month, hourly_rate, billing_rate,
                           base_salary, bonus, commission_tax_rate,
                           tax_data["tax_percentage"], tax_data, roles=roles,
                           vacation_days=vacation_days)

def calculate_salary(year, month, hourly_rate, billing_rate, base_salary,
                    bonus, commission_tax_rate, tax_rate,
                    tax_data=None, roles=(), vacation_days=0):
    # year/month er utbetalingsmåned; provisjonen gjelder timene måneden før
    comm_year, comm_month = SalaryCalculator.get_commission_period(year, month)
    work_hours = SalaryCalculator.get_work_hours(comm_year, comm_month, vacation_days)
    commission = SalaryCalculator.calculate_commission(
        hourly_rate, work_hours, billing_rate, roles
    )
    norm_hours = work_hours * get_norm_factor(roles)

    if month == 11:
        commission_tax_rate /= 2
        tax_rate /= 2
        st.warning("📅 **Utbetaling i november:** Skattesatsen er halvert (halv skatt)")

    pre_tax = commission + base_salary + bonus
    post_tax = (commission * (1 - commission_tax_rate/100)) + \
               (base_salary * (1-tax_rate/100)) + \
               (bonus * (1 - commission_tax_rate/100))

    commission_after_tax = commission * (1 - commission_tax_rate/100)
    total_tax = pre_tax - post_tax

    # Display results with professional stylin
    st.markdown("## 📈 Beregningsresultater")

    # Key metrics in highlighted cards
    st.markdown(
        f"""
        <div class="metric-container">
            <div class="metric-card highlight">
                <div class="metric-label">Utbetalt (etter skatt)</div>
                <div class="metric-value">{post_tax:,.0f} kr</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Brutto lønn</div>
                <div class="metric-value">{pre_tax:,.0f} kr</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Provisjon</div>
                <div class="metric-value">{commission:,.0f} kr</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Total skatt</div>
                <div class="metric-value">{total_tax:,.0f} kr</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Detailed breakdown table
    st.markdown("### 📋 Detaljert oversikt")

    results_df = pd.DataFrame({
        'Kategori': [
            '💵 Grunnlønn (før skatt)',
            '💵 Grunnlønn (etter skatt)',
            '📊 Provisjon (før skatt)',
            '📊 Provisjon (etter skatt)',
            '🎁 Bonus (før skatt)',
            '➕ Total brutto',
            '✅ Total utbetalt'
        ],
        'Beløp': [
            f"{base_salary:,.0f} kr",
            f"{base_salary * (1 - tax_rate/100):,.0f} kr",
            f"{commission:,.0f} kr",
            f"{commission_after_tax:,.0f} kr",
            f"{bonus:,.0f} kr",
            f"{pre_tax:,.0f} kr",
            f"{post_tax:,.0f} kr"
        ]
    })

    st.dataframe(
        results_df,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Kategori": st.column_config.TextColumn("Kategori", width="large"),
            "Beløp": st.column_config.TextColumn("Beløp", width="medium"),
        }
    )

    # Additional info - dark mode compatible
    st.markdown(
        f"""
        <div class="info-box">
            <p>
                <strong style="color: #60a5fa;">ℹ️ Beregningsgrunnlag:</strong>
                <span style="color: #cbd5e1;">Lønn for {MONTH_NAMES[month]} {year} • Provisjon av {work_hours:.1f} arbeidstimer i {MONTH_NAMES[comm_month]} {comm_year} • Feriedager: {vacation_days} • Faktureringsgrad: {billing_rate:.1f}% • Roller: {", ".join(roles) or ROLE_KONSULENT} • Normtid provisjon: {norm_hours:.1f} t</span>
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if tax_data:
        st.markdown("### 🏛️ Skattedetaljer fra Skatteetaten")
        tax_details_df = pd.DataFrame({
            'Kategori': ['Månedslønn', 'Tabelltrekk', 'Beregnet trekkprosent'],
            'Verdi': [
                f"{base_salary:,.0f} kr",
                f"{tax_data['tax']:,.0f} kr",
                f"{tax_data['tax_percentage']:.1f}%"
            ]
        })

        st.dataframe(
            tax_details_df,
            hide_index=True,
            use_container_width=True,
        )


if __name__ == "__main__":
    main()
