# FINA1310 symbol dictionary (see README)
import re
def LEC(name):
    m=re.search(r'-L(\d\d)\.html$',name)
    return 'L'+m.group(1) if m else None

# ---------- shared entries ----------
PV   = (r'PV', 'present value: what a later amount is worth today', r'\bPV', 't')
FV   = (r'FV_t', 'future value: what an amount grows to after \\(t\\) periods', r'\bFV', 't')
r_   = (r'r', 'interest (discount) rate per period, as a decimal', sym('r'), 'm')
t_   = (r't', 'number of periods (or a point in time: \\(t=0\\) is today)', sym('t'), 'm')
CFt  = (r'CF_t', 'cash flow at time \\(t\\) (\\(+\\) in, \\(-\\) out)', r'CF_', 't')
g_   = (r'g', 'growth rate per period', sym('g'), 'm')
AF   = (r'AF(r,t)', 'annuity factor: PV of \\$1 a period for \\(t\\) periods at rate \\(r\\) \\(=\\frac{1-(1+r)^{-t}}{r}\\)', r'AF\s*\(|AF\\!|\bAF\b', 't')
C_   = (r'C', 'the level cash flow paid every period', sym('C', '('), 'm')
NPV  = (r'NPV', 'net present value = PV of all cash flows − cost today', r'\bNPV\b', 't')
IRR  = (r'IRR', 'internal rate of return: the rate that makes NPV = 0', r'\bIRR\b', 't')
Rf   = (r'R_f', 'risk-free rate (e.g. T-bill yield)', r'R_f', 'm')
RM   = (r'R_M', 'return on the whole market portfolio', r'R_M', 'm')
MRP  = (r'E(R_M)-R_f', 'market risk premium: extra return for holding the market', r'E\(R_M\)\s*-\s*R_f', 'm')
beta = (r'\beta', 'beta: how much the asset moves with the market (systematic risk)', r'\\beta(?![_])', 'm')
P0   = (r'P_0', 'price today', r'P_0', 'm')
D0   = (r'D_0', 'dividend just paid (today)', r'D_0', 'm')
D1   = (r'D_1', 'next year\'s dividend \\(=D_0(1+g)\\)', r'D_1', 'm')
OCF  = (r'OCF', 'operating cash flow = cash the project\'s operations bring in each year', r'\bOCF\b', 't')
EBIT = (r'EBIT', 'earnings before interest and taxes', r'\bEBIT\b', 't')
Tt   = (r'T', 'tax rate', sym('T'), 'm')
Dd   = (r'D', 'depreciation for the year', sym('D'), 'm')
DT   = (r'D\,T', 'depreciation tax shield: tax saved because depreciation is deductible', r'D\s*(\\,|\\times)?\s*T\b', 'm')
P_   = (r'P', 'selling price per unit', sym('P', '/'), 'm')
v_   = (r'v', 'variable cost per unit', sym('v'), 'm')
Q_   = (r'Q', 'number of units sold per year', sym('Q'), 'm')
FC   = (r'FC', 'fixed costs per year', r'\bFC\b', 't')
NWC  = (r'NWC', 'net working capital = current assets − current liabilities (inventory, receivables…)', r'\bNWC', 't')
dNWC = (r'\Delta NWC', 'change in net working capital (cash tied up or released)', r'\\Delta\s*NWC', 'm')
TC   = (r'T_C', 'corporate tax rate', r'T_C', 'm')
RE   = (r'R_E', 'cost of equity: return shareholders require', r'R_E', 'm')
RD   = (r'R_D', 'cost of debt: return lenders require (pre-tax, ≈ YTM)', r'R_\{?D', 'm')
WACC = (r'WACC', 'weighted average cost of capital: the firm\'s overall required return', r'\bWACC', 't')
E_   = (r'E', 'market value of equity', sym('E', '('), 'm')
D_   = (r'D', 'market value of debt', sym('D', ','), 'm')
V_   = (r'V', 'value of the whole firm \\(=E+D\\)', sym('V'), 'm')
DE   = (r'D/E', 'debt-to-equity ratio (leverage)', r'D/E', 'm')
DV   = (r'E/V,\ D/V', 'weights: share of the firm financed by equity, by debt', r'[ED]/V|\\frac\{[ED]\}\{V\}', 'm')
CAPM = (r'CAPM', 'capital asset pricing model: \\(E(R)=R_f+\\beta\\,[E(R_M)-R_f]\\)', r'\bCAPM\b', 't')

D = {}
D['L01'] = [
    (r'\text{Net cash flow}', 'inflows − outflows over the same period', r'Net cash flow', 't'),
    r_,
]
D['L02'] = [PV, FV, r_, t_, CFt, g_,
    (r'\ln', 'natural log; used to solve for \\(t\\) when it is in the exponent', r'\\ln', 'm')]
D['L03'] = [PV, FV, CFt, NPV, r_, t_, C_, AF,
    (r'PV_{\text{due}},\ FV_{\text{due}}', 'annuity due: payments at the START of each period (= ordinary × \\((1+r)\\))', r'_\{\\text\{due\}\}', 'm'),
    (r'PV_{\text{ord}}', 'ordinary annuity: payments at the END of each period', r'_\{\\text\{ord\}\}', 'm'),
    g_,
    (r'q', 'ratio \\(\\frac{1+g}{1+r}\\) between one discounted payment and the next', sym('q'), 'm'),
    (r'APR', 'annual percentage rate: the quoted rate = periodic rate × \\(m\\)', r'\bAPR\b', 't'),
    (r'EAR', 'effective annual rate: what you really earn in a year after compounding', r'\bEAR\b', 't'),
    (r'm', 'number of compounding periods per year', sym('m'), 'm'),
    (r'V_{t}', 'value of the stream at time \\(t\\)', r'V_\{?\d', 'm'),
]
D['L04'] = [
    (r'C', 'coupon: dollar interest paid each period (= coupon rate × \\(F\\))', sym('C'), 'm'),
    (r'F', 'face (par) value, repaid at maturity', sym('F'), 'm'),
    (r'r', 'yield to maturity per period: the market\'s discount rate for the bond', sym('r'), 'm', ['s0','s1','s2','s3','s4','s6','s7','s8','s9','s10']),
    (r'r', 'real interest rate (growth in buying power)', sym('r'), 'm', ['s5','s7','s8','s9']),
    (r't', 'number of periods to maturity', sym('t'), 'm'),
    AF,
    (r'YTM', 'yield to maturity: the \\(r\\) that makes PV of the bond\'s cash flows = its price', r'\bYTM\b', 't'),
    (r'P_0,\ P_1', 'bond price today, one period from now', r'P_[01]', 'm'),
    (r'P_s', 'price when you sell, at time \\(s\\)', r'P_s', 'm'),
    (r's', 'when you sell (holding period, \\(s<t\\))', sym('s'), 'm'),
    (r'R', 'nominal interest rate (growth in dollars)', sym('R'), 'm'),
    (r'h', 'inflation rate', sym('h'), 'm'),
    PV,
]
D['L05'] = [
    (r'D_t', 'dividend paid at time \\(t\\)', r'D_t\b|D_\{t', 'm'),
    D0, D1,
    (r'D', 'constant dividend paid every year (zero growth)', sym('D'), 'm'),
    (r'P_0', 'share price today', r'P_0', 'm'),
    (r'P_t', 'share price at time \\(t\\)', r'P_t\b|P_\{t', 'm'),
    (r'R', 'required return on the stock (the discount rate)', sym('R'), 'm'),
    (r'g', 'dividend growth rate per year', sym('g'), 'm'),
    (r'T', 'year when constant growth starts (end of the uneven stage)', sym('T'), 'm'),
    (r'P_T', 'price at year \\(T\\) = PV (at \\(T\\)) of all dividends after \\(T\\)', r'P_T', 'm'),
    (r'g_1,\ g_2', 'growth rate in stage 1, and after (stage 2)', r'g_[12]', 'm'),
    (r'C', 'level payment (perpetuity recap)', sym('C'), 'm'),
    (r'r', 'discount rate (recap from L3)', sym('r'), 'm'),
    (r'P/E', 'price-to-earnings multiple: price ÷ earnings per share', r'P/E', 't'),
    (r'E_1', 'next year\'s earnings per share', r'E_1', 'm'),
    (r'b', 'payout ratio: fraction of earnings paid as dividends', sym('b'), 'm'),
]
D['L06'] = [
    (r'R', 'return (as a %)', sym('R'), 'm'),
    (r'R_t', 'return in year \\(t\\)', r'R_t\b|R_\{t|R_[1-9T]\b', 'm'),
    (r'T', 'number of years of data', sym('T'), 'm'),
    (r'\bar R', 'arithmetic average return', r'\\bar R', 'm'),
    (r'R_G', 'geometric average return (compound growth rate)', r'R_G', 'm'),
    (r'D_{t+1},\ P_t', 'dividend received, and price at the start of the year', r'D_\{t\+1\}|D_1', 'm'),
    (r'\sigma^2,\ \sigma', 'variance, standard deviation: how spread out returns are (total risk)', r'\\sigma', 'm'),
    (r'p_s', 'probability that state \\(s\\) happens', r'p_s|p_\d|(?<![A-Za-z\\])p(?![A-Za-z_])', 'm'),
    (r'R_s', 'return if state \\(s\\) happens', r'R_s|R_\{[AB],s', 'm'),
    (r'N', 'number of possible states', sym('N'), 'm'),
    (r'E(R)', 'expected return: probability-weighted average', r'E\(R', 'm'),
    (r'R_A,\ R_B', 'returns on asset A, asset B', r'R_[AB]|R_\{[AB]', 'm'),
    (r'w_i', 'portfolio weight: fraction of your money in asset \\(i\\)', r'w_|(?<![A-Za-z\\])w(?![A-Za-z])', 'm'),
    (r'\text{Cov}', 'covariance: do two returns move together (+) or opposite (−)?', r'Cov', 't'),
    (r'\rho', 'correlation, from −1 to +1 (= Cov scaled by \\(\\sigma_A\\sigma_B\\))', r'\\rho', 'm'),
    (r'\sigma_P', 'portfolio standard deviation', r'\\sigma_P', 'm'),
    (r'n', 'number of assets in the portfolio', sym('n'), 'm'),
    (r'\Sigma', 'sum: add up the terms', r'\\sum|\\Sigma', 'm'),
    (r'U', 'unexpected (surprise) part of a return', sym('U'), 'm'),
    (r'm', 'systematic surprise: hits the whole market', sym('m'), 'm'),
    (r'\varepsilon', 'unsystematic surprise: hits only this firm (diversifiable)', r'\\varepsilon', 'm'),
    beta,
    (r'\beta_P', 'portfolio beta = weighted average of the betas', r'\\beta_P', 'm'),
    Rf, RM, MRP, CAPM,
    (r'SML', 'security market line: the CAPM line of \\(E(R)\\) against \\(\\beta\\)', r'\bSML\b', 't'),
]
D['L07'] = [NPV, IRR, CFt,
    (r'CF_0', 'cash flow today (usually the investment, negative)', r'CF_0', 'm'),
    (r'r', 'required return (discount rate) for the project', sym('r'), 'm'),
    t_, AF,
    (r'PI', 'profitability index = PV of future cash flows ÷ initial investment', r'\bPI\b', 't'),
    (r'AAR', 'average accounting return = average net income ÷ average book value', r'\bAAR\b', 't'),
]
L8 = [NPV, IRR, OCF,
    (r'CFFA', 'cash flow from assets = OCF − NCS − ΔNWC', r'\bCFFA\b', 't'),
    (r'NCS', 'net capital spending (buying minus selling fixed assets)', r'\bNCS\b', 't'),
    NWC, dNWC, EBIT, Dd, Tt, DT, P_, v_, Q_, FC,
    (r'BV', 'book value: cost − accumulated depreciation', r'\bBV\b', 't'),
    (r'MV', 'market value: what the asset actually sells for (salvage)', r'\bMV\b', 't'),
    (r'EAC', 'equivalent annual cost: PV of costs spread into a level yearly amount', r'\bEAC', 't'),
    (r'C', 'level yearly cash flow', sym('C'), 'm'),
    (r'r', 'required return (discount rate)', sym('r'), 'm'), t_, AF]
D['L08'] = L8
D['L09'] = [NPV, OCF,
    (r'I', 'initial investment', sym('I'), 'm'),
    P_, v_, Q_, FC, Dd, Tt, DT,
    (r'OCF^*', 'OCF needed to make NPV = 0 (financial break-even)', r'OCF\^\*', 'm'),
    (r'DOL', 'degree of operating leverage: % change in OCF per 1% change in \\(Q\\)', r'\bDOL\b', 't'),
    (r'\Delta', 'change in (e.g. \\(\\Delta v\\) = change in variable cost)', r'\\Delta', 'm'),
    (r'r', 'required return (discount rate)', sym('r'), 'm'), t_, AF]
D['L10'] = [NPV, CFt,
    (r'r', 'discount rate for the project', sym('r'), 'm'),
    RE, P0, D0, D1, g_, Rf, beta,
    (r'\beta_E', 'equity beta', r'\\beta_E', 'm'),
    MRP,
    (r'R_P', 'cost of preferred stock', r'R_P', 'm'),
    (r'D', 'fixed preferred dividend paid each year', sym('D', ','), 'm', ['s3']),
    (r'D', 'market value of debt', sym('D', ','), 'm', ['s0','s1','s2','s4','s5','s6','s7','s8','s9']),
    RD, TC,
    (r'R_D(1-T_C)', 'after-tax cost of debt (interest is tax-deductible)', r'R_\{?D\S*\(1-T_C\)', 'm'),
    E_,
    (r'P', 'market value of preferred stock', sym('P'), 'm', ['s4','s7','s8','s9']),
    (r'V', 'value of the firm \\(=E+P+D\\)', sym('V'), 'm'),
    DV, WACC,
    (r'f', 'flotation cost: fraction of money raised lost to issuing costs', sym('f'), 'm'),
    (r'f_A,\ f_E,\ f_D', 'weighted average / equity / debt flotation cost', r'f_[AED]', 'm'),
]
D['L11'] = [V_, E_, D_,
    (r'V_U', 'value of the unlevered firm (no debt)', r'V_U', 'm'),
    (r'V_L', 'value of the levered firm (has debt)', r'V_L', 'm'),
    (r'R_A', 'return on assets: the firm\'s overall cost of capital (no-tax MM)', r'R_A', 'm'),
    (r'R_U', 'cost of capital of the unlevered firm', r'R_U', 'm'),
    RE, RD, Rf, TC, DE, DV, WACC, EBIT,
    (r'T_C D', 'PV of the interest tax shield (perpetual debt)', r'T_C\s*(\\times\s*)?D', 'm'),
    (r'D^*', 'optimal amount of debt', r'D\^\*', 'm'),
    (r'P', 'share price', sym('P'), 'm'),
    (r'N', 'number of shares repurchased', sym('N'), 'm'),
    (r'MM', 'Modigliani–Miller propositions', r'\bMM\b', 't'),
    (r'CF_t', 'firm\'s cash flow at time \\(t\\)', r'CF_', 'm'),
]
D['L12'] = [
    (r'IPO', 'initial public offering: first sale of shares to the public', r'\bIPO', 't'),
    (r'VC', 'venture capital (investor in young private firms)', r'\bVC\b', 't'),
    (r'R', 'required return', sym('R'), 'm'),
    (r'g', 'growth rate', sym('g'), 'm'),
]


# ===== 17 Dec 2026: every symbol on screen defined (audit.py) =====
D['L01'] += [V_, E_, D_]
D['L02'] += [S('m', 'number of compounding periods per year'), S('n', 'number of years (or the year number)')]
D['L03'] += [
 S('A,\\ B', 'value of option A / option B', 'A | B', n=['s2'], g=[]),
 S('B_k,\\ B_{k-1}', 'loan balance left after payment \\(k\\) (and after the one before)', 'B_k | B_{k-1}'),
 S('I_k', 'interest part of payment \\(k\\)'), S('L', 'loan amount'),
 S('C_0,\\ C_1', 'payment today; first payment, one period from now', 'C_0 | C_1'),
 S('P_0', 'price today'), S('T', 'the date at which the stream is valued'), S('V_T', 'value of the cash-flow list at date \\(T\\)'),
 S('k', 'counts the periods (cash flow number \\(k\\), at time \\(k\\))'), S('n', 'number of payments'),
 S('p', 'number of payments per year'), S('r_{pay}', 'interest rate per payment period'),
]
D['L04'] += [FV, S('P,\\ P_2,\\ P_3', 'bond price (at time 2, at time 3)', 'P | P_2 | P_3'),
             S('r_1,\\ r_2', 'two trial yields (trial and error for the YTM)', 'r_1 | r_2')]
D['L05'] += [AF, PV, S('D_2,\\ D_3,\\dots,D_8', 'dividend paid at time 2, 3, … 8', 'D_2 | D_3 | D_4 | D_5 | D_6 | D_7 | D_8'),
             S('D_T', 'dividend at year \\(T\\)'), S('E', 'earnings per share'),
             S('P', 'share price'), S('P_1,\\ P_2,\\dots,P_7', 'share price at time 1, 2, … 7', 'P_1 | P_2 | P_3 | P_4 | P_7'),
             S('P_{cum}', 'price just before the dividend is paid (cum-dividend)'), t_]
D['L06'] += [
 S('A,\\ B', 'asset A, asset B', 'A | B', n=[], g=['L6-3']),
 S('D_1', 'dividend received at the end of the year', 'D_{1}'),
 S('E,\\ E_A,\\ E_B', 'expected return (\\(E(R)\\)); of asset A, asset B', 'E | E_A | E_B'),
 S('P_0,\\ P_1,\\ P_t,\\ P_{t+1}', 'price at the start and the end of the holding period', 'P_0 | P_1 | P_t | P_{t+1}'),
 S('R_N,\\ p_N', 'return and probability in the last state \\(N\\)', 'R_N | p_N'),
 S('R_i,\\ \\beta_i,\\ i', 'return and beta of asset \\(i\\); \\(i\\) numbers the assets', 'R_i | \\beta_i | i'),
 S('j', 'a second asset number (pairs \\(i\\), \\(j\\))'),
 S('R_P', 'portfolio return'),
 S('\\beta_1,\\dots,\\beta_n,\\ \\beta_A,\\ \\beta_B', 'beta of asset 1, …, \\(n\\); of asset A, B', '\\beta_1 | \\beta_2 | \\beta_n | \\beta_A | \\beta_B'),
 S('\\beta_M', 'beta of the market itself (= 1)'),
 S('g', 'capital-gain yield (price growth rate)'),
 S('h', 'inflation rate'), S('r', 'real return'),
 S('p_{rec}', 'probability of a recession'),
 S('s', 'numbers the possible states'), S('s_x', 'calculator key: sample standard deviation'),
 S('t', 'numbers the years'), S('x', 'the unknown return being solved for'),
]
D['L07'] += [PV, S('A,\\ B', 'project A, project B (superscripts on \\(CF\\))', 'A | B'),
             S('C', 'level yearly cash flow'), S('T', 'project life (number of years)'), S('n', 'whole years before payback'),
             S('k', 'year of the first payment'),
             S('EAR', 'effective annual rate'),
             S('IRR_A,\\ NPV_A,\\ PI_A,\\dots', 'IRR, NPV, PI of project A (B, X, Y)', 'IRR_A | IRR_B | NPV_A | NPV_B | NPV_X | NPV_Y | PI_A | PI_B'),
             S('NI_t', 'net income in year \\(t\\)'), S('x', 'shorthand \\(1/(1+IRR)\\)')]
D['L08'] += [PV, CFt,
 S('CF_0,\\ OCF_t,\\ NCS_t', 'cash flow today; OCF and net capital spending in year \\(t\\)', 'CF_0 | OCF_t | NCS_t'),
 S('BV_2,\\dots,BV_5,\\ BV_{old}', 'book value after year 2, …, 5; of the old machine', 'BV_2 | BV_3 | BV_4 | BV_5 | BV_{old}'),
 S('MV_{old}', 'market (sale) value of the old machine'),
 S('D_{new},\\ D_{old},\\ D_{SL}', 'depreciation of the new / old machine; straight-line depreciation', 'D_{new} | D_{old} | D_{SL}'),
 S('\\Delta OCF_1,\\ \\Delta OCF_3,\\ \\Delta S', 'extra OCF in year 1, 3 from the replacement; change in sales', '\\Delta OCF_1 | \\Delta OCF_3 | \\Delta S'),
 S('\\Delta', 'change in (with − without)'),
 S('I_0', 'initial investment'), S('PV_P,\\ PV_Q,\\ PV_{end}', 'PV of the costs of machine P / Q; PV of the final-year extras', 'PV_P | PV_Q | PV_{end}'),
 S('NI_{no\\ interest}', 'net income ignoring interest', 'NI_{no interest}'),
 S('S', 'sales'), S('B', 'the second option'), S('n', 'project life (years)'),
]
D['L09'] += [PV, S('NI', 'net income'), S('NWC_0', 'working capital put in today'), S('OCF_{target}', 'OCF the break-even is aiming at')]
D['L10'] += [PV, RM, S('T', 'last year of the project'), S('D_3', 'value of the third type of debt'),
             S('\\beta_{project},\\ r_{project}', 'beta and discount rate of the project itself', '\\beta_{project} | r_{project}')]
D['L11'] += [S('T', 'last year'), S('P_0', 'share price before the announcement'), S('NP', 'cost of the buyback (shares × price)'),
             S('V_{ABC}', 'value of firm ABC'), S('W', 'your own money invested (homemade leverage)'),
             S('\\beta_A,\\ \\beta_D,\\ \\beta_E', 'asset, debt and equity beta', '\\beta_A | \\beta_D | \\beta_E'),
             S('n', 'life of the loan (years)')]
D['L12'] += [S('I', 'new money invested in the round'),
 S('N_{before},\\ N_{new}', 'shares before the round; new shares issued', 'N_{before} | N_{new}'),
 S('s_{new},\\ s_{old}', 'ownership share of the new / old investors', 's_{new} | s_{old}'),
 S('P', 'price per share'), S('P_0,\\ P_1', 'offer price; first-day closing price', 'P_0 | P_1'),
 S('n,\\ p,\\ c,\\ d', 'shares sold; probability of a Peach; cash returned; Lemon loss fraction', 'n | p | c | d', n=[], g=['L12-4']),
 S('f,\\ k', 'fraction of shares sold; votes per share of the superior class', 'f | k')]
D['L02'] += [S('N', 'calculator key: number of periods')]
D['L05'] += [S('N', 'number of shares')]
D['L04'] += [S('V_1', 'bond value at the trial yield \\(r_1\\)')]
D['L10'] += [S('C', 'level yearly cash flow')]
D['L11'] += [S('V_{XYZ}', 'value of firm XYZ')]
D['L08'] += [S('A', 'option A', n=['s9'], g=[])]
