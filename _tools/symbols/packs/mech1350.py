# MECH1350 Introduction to Mechanical Engineering symbol dictionary (see README)
import re
def LEC(name):
    m = re.match(r'(?:note|guide)-([TtHhFf]\d)\.html$', name)
    if m: return m.group(1).upper()
    if name == 'guide-prev.html': return 'PREV'
    return None

rho = ('\\rho', 'density (mass per volume)', r'\\rho', 'm')
gam = ('\\gamma', 'specific weight \\(=\\rho g\\) (weight per volume)', r'\\gamma', 'm')
g_  = ('g', 'gravitational acceleration \\(9.81\\ \\mathrm{m/s^2}\\)', sym('g'), 'm')
p_  = ('p,\\ P', 'pressure (gauge unless stated)', sym('p', '_') + '|' + sym('P', '_'), 'm')
pA  = ('p_A,\\ p_1,\\dots', 'pressure at point \\(A\\), section 1, …', r'p_\{?[A-Z0-9]|P_\{?[0-9]', 'm')
h_  = ('h', 'depth below the free surface (or height of a column)', sym('h', '_'), 'm')
z_  = ('z', 'height above a chosen datum', sym('z', '_'), 'm')
SG  = ('SG', 'specific gravity: density ÷ density of water', r'\bSG\b|relative density', 't')
V_  = ('V', 'flow speed (F chapters) / volume (H, T chapters)', sym('V', '_'), 'm')
A_  = ('A', 'area', sym('A', '_'), 'm')
mu  = ('\\mu', 'dynamic viscosity: how strongly the fluid resists shearing', r'\\mu', 'm')
nu  = ('\\nu', 'kinematic viscosity \\(=\\mu/\\rho\\)', r'\\nu', 'm')
tau = ('\\tau', 'shear stress', r'\\tau', 'm')
dudy= ('\\mathrm du/\\mathrm dy', 'velocity gradient (rate of shearing) across the flow', r'd\s*u\s*/\s*\\?m?a?t?h?r?m?\{?\s*d\s*y|\\frac\{\\mathrm du\}|\\frac\{du\}', 'm')
sig = ('\\sigma', 'surface tension (force per unit length of contact line)', r'\\sigma', 'm')
th  = ('\\theta', 'angle (contact angle / plate inclination / deflection angle)', r'\\theta', 'm')
Ev  = ('E_v,\\ K', 'bulk modulus: how hard the fluid is to compress', r'E_\{?v|' + sym('K'), 'm')
# hydrostatics
FR  = ('F_R', 'resultant hydrostatic force on the surface', r'F_\{?R', 'm')
hc  = ('h_c', 'depth of the centroid of the surface', r'h_\{?c\b|h_\{?c\}', 'm')
yc  = ('y_c,\\ y_R', 'distance along the plate to the centroid / to the centre of pressure', r'y_\{?[cR]', 'm')
hR  = ('h_R', 'depth of the centre of pressure (where \\(F_R\\) acts)', r'h_\{?R', 'm')
Ic  = ('I_{xc}', 'second moment of area of the surface about its centroid', r'I_\{?x?x?,?\s*c|I_\{?c\b|I_c', 'm')
FHV = ('F_H,\\ F_V', 'horizontal and vertical components of the force on a curved surface', r'F_\{?[HV]\b|F_\{?[HV]\}', 'm')
FB  = ('F_B', 'buoyant force (upthrust) = weight of fluid displaced', r'F_\{?B', 'm')
W_  = ('W', 'weight', sym('W', '_'), 'm')
Tt  = ('T', 'tension in a cable or rope', sym('T', '_'), 'm')
Vd  = ('V_d', 'displaced volume', r'V_\{?d', 'm')
GM  = ('G,\\ B,\\ M', 'centre of gravity, centre of buoyancy, metacentre', r'\bGM\b|\bBM\b|\\overline\{GM|\\overline\{BM', 'm')
# fluids
Q_  = ('Q', 'volume flow rate \\(=AV\\)', sym('Q', '_'), 'm')
md  = ('\\dot m', 'mass flow rate \\(=\\rho AV\\)', r'\\dot\s*\{?m', 'm')
Re  = ('Re', 'Reynolds number \\(\\rho VD/\\mu\\): laminar below ~2300, turbulent above ~4000', r'\bRe\b|\\mathrm\{Re\}|\\text\{Re\}', 't')
D_  = ('D,\\ d', 'pipe or jet diameter', sym('D', '_') + '|' + sym('d'), 'm')
V12 = ('V_1,\\ V_2', 'speed at section 1, section 2', r'[VU]_\{?[0-9]', 'm')
Hh  = ('H', 'total head = pressure head + velocity head + height', sym('H', '_'), 'm')
Cd  = ('C_d', 'discharge coefficient (real ÷ ideal flow)', r'C_\{?[dv]\b', 'm')
Rxy = ('R_x,\\ R_y', 'force components the support (or fluid) exerts', r'R_\{?[xy]|F_\{?[xy]\b', 'm')
CD  = ('C_D', 'drag coefficient', r'C_\{?D', 'm')
FD  = ('F_D', 'drag force', r'F_\{?D', 'm')
hL  = ('h_L', 'head loss (energy lost to friction, as a height)', r'h_\{?L', 'm')
Sg  = ('\\sum', 'add up', r'\\sum', 'm')
# thermo
T_  = ('T', 'temperature (K in formulas)', sym('T', '_'), 'm')
v_  = ('v', 'specific volume (volume per kg)', sym('v', '_'), 'm')
m_  = ('m', 'mass', sym('m', '_'), 'm')
x_  = ('x', 'quality: fraction of the mixture that is vapour', sym('x'), 'm')
vf  = ('v_f,\\ v_g,\\ v_{fg}', 'specific volume of saturated liquid, saturated vapour, and their difference', r'[vuh]_\{?f|[vuh]_\{?g|[vuh]_\{?fg', 'm')
u_  = ('u,\\ U', 'internal energy (per kg / total)', sym('u') + '|' + sym('U'), 'm')
h2  = ('h', 'enthalpy per kg \\(=u+Pv\\)', sym('h', '_'), 'm')
Tsat= ('T_{sat},\\ P_{sat}', 'boiling temperature at that pressure (and vice versa)', r'_\{?\\?(text|rm|mathrm)?\s*\{?sat', 'm')
Qh  = ('Q', 'heat added to the system (+ in)', sym('Q', '_'), 'm')
Wk  = ('W', 'work done by the system (+ out)', sym('W', '_'), 'm')
dU  = ('\\Delta U', 'change in internal energy', r'\\Delta\s*U', 'm')
cv  = ('c_v,\\ c_p', 'specific heat at constant volume / pressure', r'c_\{?[vp]', 'm')
Rg  = ('R', 'gas constant for this gas (ideal-gas law \\(PV=mRT\\))', sym('R', '_'), 'm')
eta = ('\\eta', 'efficiency', r'\\eta', 'm')
COP = ('COP', 'coefficient of performance (refrigerator / heat pump)', r'\bCOP', 't')
THL = ('T_H,\\ T_L', 'hot and cold reservoir temperatures', r'[TQ]_\{?[HL]\b', 'm')
qd  = ('\\dot Q,\\ q', 'heat transfer rate (W)', r'\\dot\s*\{?Q|' + sym('q'), 'm')
k_  = ('k', 'thermal conductivity of the material', sym('k', '_'), 'm')
hcv = ('h', 'convection heat transfer coefficient', sym('h', '_'), 'm')
L_  = ('L', 'thickness of a layer', sym('L', '_'), 'm')
Rth = ('R', 'thermal resistance: \\(L/kA\\) (conduction), \\(1/hA\\) (convection)', sym('R', '_') + r'|R_\{?\d', 'm')
eps = ('\\varepsilon', 'emissivity (0–1): how well the surface radiates', r'\\varepsilon', 'm')
sgb = ('\\sigma', 'Stefan–Boltzmann constant \\(5.67\\times10^{-8}\\ \\mathrm{W/m^2K^4}\\)', r'\\sigma', 'm')
Ts  = ('T_s,\\ T_\\infty', 'surface temperature and surrounding fluid temperature', r'T_\{?(s|\\infty)', 'm')

D = {
 'T1': [p_, rho, g_, h_, T_, m_, Qh, Wk],
 'T2': [p_, T_, v_, m_, x_, vf, u_, h2, Tsat, Qh],
 'T3': [qd, k_, A_, L_, Rth, hcv, Ts, T_, eps, sgb],
 'T4': [Qh, Wk, dU, u_, m_, cv, T_, Rg, p_, v_, eta, COP, THL],
 'H1': [rho, gam, g_, mu, nu, tau, dudy, sig, th, Ev, SG, V_, A_, h_],
 'H2': [p_, pA, rho, gam, g_, h_, z_, SG],
 'H3': [FR, hc, yc, hR, Ic, FHV, A_, rho, gam, g_, p_, th, W_],
 'H4': [FB, W_, Tt, Vd, rho, gam, g_, V_, GM],
 'F1': [rho, mu, nu, Re, V_, D_, tau],
 'F2': [Q_, md, V_, V12, A_, D_, rho, Sg],
 'F3': [p_, pA, V_, V12, z_, g_, rho, gam, Hh, Q_, A_, Cd, h_],
 'F4': [md, V_, V12, Rxy, p_, pA, A_, rho, Q_, th, CD, FD, hL, Sg],
}
D['PREV'] = [Qh, Wk, THL, eta, COP, T_, FB, W_, GM, Vd, rho, g_]

_Vs = ('V', 'flow speed', sym('V', '_'), 'm')
_Vv = ('V', 'volume', sym('V', '_'), 'm')
for k in D:
    D[k] = [(_Vs if k.startswith('F') else _Vv) if e is V_ else e for e in D[k]]

# ===== 17 Dec 2026: every symbol on screen defined (audit.py) =====
_pg = S('p_{abs},\\ p_{gauge},\\ p_{vac},\\ p_{atm}', 'absolute pressure; gauge pressure (above atmospheric); vacuum (below atmospheric); atmospheric pressure',
        'p_{abs} | p_{gauge} | p_{vac} | p_{atm} | P_{atm}')
D['T1'] += [_pg, S('\\upsilon,\\ v', 'specific volume \\(=V/m=1/\\rho\\)', '\\upsilon'),
 S('V', 'volume (in \\(E=U+\\tfrac12mV^2+mgz\\): velocity)'), S('E,\\ e', 'total energy of a system; per kilogram', 'E | e'),
 S('U,\\ u,\\ \\Delta u', 'internal energy; per kilogram; its change', 'U | u | \\Delta u'),
 S('KE,\\ PE,\\ ke,\\ pe', 'kinetic and potential energy (small letters: per kilogram)', 'k'),
 S('z', 'height above a datum'), S('F', 'force'), S('s', 'distance moved'), S('t', 'time'), S('a', 'acceleration'),
 S('\\theta', 'angle between force and displacement'), S('A', 'area (of the piston or face)'), S('L', 'height of the liquid column (level difference)'),
 S('R,\\ \\bar R,\\ M', 'gas constant of this gas \\(=\\bar R/M\\); universal gas constant; molar mass', 'R | \\bar R | M'),
 S('c', 'specific heat'), S('D', 'diameter of the vent'), S('r', 'radius of the Earth'),
 S('\\sigma', 'Stefan–Boltzmann constant'), S('T_C,\\ T_F', 'temperature in °C, in °F', 'T_C | T_F'), S('x', 'the unknown temperature'),
 S('p_{top},\\ p_{bottom}', 'pressure on the top / bottom face', 'p_{top} | p_{bottom}'), S('p_{vapor},\\ p_{sat}', 'vapour pressure; saturation pressure', 'p_{vapor} | p_{sat}'),
 S('\\mathbf D,\\ \\mathbf B,\\ \\mathbf E,\\ \\mathbf H,\\ \\mathbf J', 'electromagnetic fields in Maxwell\'s equations (named only, not used)', '\\mathbf D | \\mathbf B | \\mathbf E | \\mathbf H | \\mathbf J')]
D['T2'] += [_pg, S('\\rho', 'density'), S('V,\\ V_1,\\ V_2,\\ V_3', 'volume (at state 1, 2, 3)', 'V | V_1 | V_2 | V_3'),
 S('\\Delta V,\\ \\Delta H', 'change in volume, in enthalpy (final − initial)', '\\Delta V | \\Delta H'),
 S('H,\\ H_1,\\ H_2', 'enthalpy (total) at state 1, 2', 'H | H_1 | H_2'), S('U_1,\\ U_2', 'internal energy at state 1, 2', 'U_1 | U_2'),
 S('v_1,\\dots,v_4,\\ h_1,\\ h_2,\\ u_1,\\ u_2', 'specific volume, enthalpy, internal energy at state 1, 2, …', 'v_1 | v_2 | v_3 | v_4 | h_1 | h_2 | u_1 | u_2'),
 S('P_0,\\ P_1,\\ P_2,\\ T_0,\\dots,T_3', 'pressure and temperature at state 0, 1, 2, 3', 'P_0 | P_1 | P_2 | T_0 | T_1 | T_2 | T_3'),
 S('e,\\ e_1,\\ e_2', 'specific energy (at state 1, 2)', 'e | e_1 | e_2'),
 S('T_A,\\ T_B,\\ T_C', 'temperatures of bodies A, B, C', 'T_A | T_B | T_C'),
 S('T_{cr},\\ P_{cr},\\ v_{cr}', 'critical-point temperature, pressure, specific volume', 'T_{cr} | P_{cr} | v_{cr}'),
 S('m_f,\\ m_g,\\ m_{total}', 'mass of saturated liquid, of saturated vapour, total', 'm_f | m_g | m_{total}'),
 S('V_f,\\ V_g', 'volume of the liquid / vapour', 'V_f | V_g'), S('v_{av}', 'average specific volume of the mixture'),
 S('x_1,\\ x_2', 'quality at state 1, 2', 'x_1 | x_2'),
 S('X,\\ X_A,\\ X_f,\\ X_g,\\ X_{fg}', 'any property; at state A; at saturated liquid (f), saturated vapour (g); \\(X_g-X_f\\)', 'X | X_A | X_f | X_g | X_{fg}'),
 S('Y,\\ y,\\ y_f,\\ y_g,\\ y_{fg}', 'any extensive property and its value per kg (saturated liquid, vapour, difference)', 'Y | y | y_f | y_g | y_{fg}'),
 S('f,\\ g,\\ fg', 'subscripts: saturated liquid, saturated vapour, their difference', 'f | g'),
 S('s,\\ s_f,\\ s_g,\\ s_{fg}', 'specific entropy (saturated liquid, vapour, difference)', 's | s_f | s_g | s_{fg}'),
 S('S', 'entropy'), S('R', 'gas constant'), S('F', 'force'), S('W', 'work'), S('A', 'piston area'), S('M', 'mass of the rocker'),
 S('A,\\ B,\\ C', 'points on the line (liquid, state, vapour)', 'B | C', n=['s16'], g=[]),
 S('Q_{finish}', 'heat to finish boiling / condensing', 'Q_{finish} | Q_{finish vap.} | Q_{finish cond.}')]

D['T3'] += [
 S('R_1,\\ R_{conv},\\ R_{rad},\\ R_{total},\\dots', 'thermal resistances (K/W): of a layer, a film, radiation, combinations; subscripts name the part (1, 2: layer; conv: convection; rad: radiation; i/o: inside/outside; series/parallel/total: combined; old/new: before/after insulation)', 'R_a | R_b | R_i | R_n | R_o | R_y | R_z | R_{ab} | R_{add} | R_{brick} | R_{combine} | R_{conv,1} | R_{conv,2} | R_{conv,i} | R_{conv,o} | R_{conv} | R_{elect} | R_{glass} | R_{insul} | R_{in} | R_{new} | R_{old} | R_{parallel} | R_{par} | R_{plaster} | R_{rad,1} | R_{rad,i} | R_{rad} | R_{resultant} | R_{series} | R_{t,i} | R_{th,1} | R_{th,2} | R_{th,3} | R_{th,convection} | R_{th,parallel} | R_{th,radiation} | R_{th,total} | R_{th} | R_{total} | R_{tot} | R_{wall,1} | R_{wall,2} | R_{wood} | R_{wool}'),
 S('T_1,\\ T_2,\\ T_A,\\ T_{12},\\dots', 'temperatures at labelled faces or nodes (\\(T_{12}\\): interface between layers 1 and 2; \\(T_x\\): at position \\(x\\); hot/cold, inner/outer, max, mid: as named; next: the next node along)', 'T_0 | T_1 | T_2 | T_3 | T_4 | T_A | T_B | T_c | T_D | T_i | T_L | T_R | T_x | T_{0.2} | T_{12} | T_{23} | T_{34} | T_{45} | T_{cold} | T_{hot} | T_{inner} | T_{outer} | T_{max} | T_{mid} | T_{next}'),
 S('T_\\infty,\\ T_{\\infty,i},\\ T_{\\infty,o}', 'temperature of the fluid far from the wall (inside, outside, 1, 2)', 'T_{infty,1} | T_{infty,2} | T_{infty,i} | T_{infty,o} | T_{infty1} | T_{infty2} | T_{infty}'),
 S('h_{conv},\\ h_{rad},\\ h_1,\\ h_i,\\dots', 'heat transfer coefficients (W/m²K): convection, radiation, combined; on side 1, 2, inside, outside', 'h_1 | h_2 | h_i | h_o | h_{combine} | h_{conv,1} | h_{conv,2} | h_{conv,i} | h_{conv,o} | h_{conv} | h_{rad,1} | h_{rad,i} | h_{rad} | h_{total}'),
 S('k_1,\\ L_1,\\ A_1,\\dots', 'conductivity, thickness and area of layer 1, 2, …, \\(n\\) (2a, 2b: the two parts of a split layer; insul, wool: that material)', 'k_1 | k_2 | k_3 | k_4 | k_i | k_n | k_{2a} | k_{2b} | k_{3a} | k_{eq} | k_{insul} | L_1 | L_2 | L_3 | L_4 | L_n | L_{2a} | L_{2b} | L_{insul} | L_{wool} | A_1 | A_2 | A_3 | A_4 | A_i | A_n | A_s | A_{3a}'),
 S('q_1,\\ q_{conv},\\ q_{rad},\\dots', 'heat rates (W) through route 1, 2, by convection, by radiation, through the named layer, before/after', 'q_1 | q_2 | q_{conv} | q_{foam} | q_{new} | q_{old} | q_{rad} | q_{steel}'),
 S('\\Delta T_{overall}', 'temperature difference end to end'),
 S('\\Delta x,\\ \\Delta x_1,\\ \\Delta x_2', 'thickness of a layer; distances from the hot / cold face', '\\Delta x | \\Delta x_1 | \\Delta x_2'),
 S('\\lambda', 'thermal conductivity (another symbol for \\(k\\))'),
 S('Q,\\ Q\'\'', 'heat transferred (J); heat flux \\(q/A\\) (W/m²)', "Q | Q''"),
 S('f', 'fraction by which the heat loss is to be cut'), S('I,\\ V', 'electric current and voltage (Ohm\'s-law analogy)', 'I | V'),
 S('B', 'second point along the bar'), S('m', 'mass of a thin slice'), S('t', 'time'), S('x,\\ y', 'position through the wall; power \\(y\\) on a calculator key', 'x | y'),
]
D['T4'] += [
 S('\\Delta', '"change in": final − initial'),
 S('\\Delta E,\\ \\Delta E_{system},\\ E_{in},\\ E_{out},\\ E', 'energy: change of the system\'s total; energy in, energy out', '\\Delta E | \\Delta E_{system} | E_{in} | E_{out} | E'),
 S('\\Delta H,\\ \\Delta h,\\ H,\\ h', 'enthalpy (total, per kg) and its change', '\\Delta H | \\Delta h | H | h'),
 S('\\Delta KE,\\ E_{hand}', 'change of kinetic energy (of the hand)', '\\Delta K | E_{hand}'),
 S('\\delta Q_{net}', 'a small net amount of heat added'),
 S('S,\\ s,\\ \\Delta s,\\ S_1,\\ S_2', 'entropy (per kg) and its change; at state 1, 2', 'S | s | \\Delta s | S_1 | S_2'),
 S('\\Delta S_{sys},\\ \\Delta S_{surr},\\ \\Delta S_{total},\\ \\Delta S_{hot},\\ \\Delta S_{cold}', 'entropy change of the system, surroundings, both, the hot body, the cold body', '\\Delta S_{sys} | \\Delta S_{surr} | \\Delta S_{total} | \\Delta S_{hot} | \\Delta S_{cold}'),
 S('S_{gen}', 'entropy generated (≥ 0; = 0 only if reversible)'),
 S('V,\\ \\Delta V', 'volume and its change', 'V | \\Delta V'),
 S('V_1,\\ V_2,\\ V_i,\\ V_A,\\ V_B,\\ V_C,\\ V_{tot}', 'volume of tank/state 1, 2, \\(i\\), A, B, C; total volume', 'V_1 | V_2 | V_i | V_A | V_B | V_C | V_{tot}'),
 S('V_{max},\\ V_{min},\\ r', 'largest and smallest cylinder volume; compression ratio', 'V_{max} | V_{min} | r'),
 S('v_{table},\\ v_{ideal}', 'specific volume from the steam tables / from the ideal-gas law', 'v_{table} | v_{ideal}'),
 S('V_{hand},\\ m_{hand}', 'speed and mass of the hand', 'V_{hand} | m_{hand}'),
 S('\\dot m_1,\\ \\dot m_2,\\ \\dot m_3', 'mass flow rate of stream 1, 2, 3', '\\dot m_1 | \\dot m_2 | \\dot m_3'),
 S('m_1,\\ m_2,\\ m_i,\\ m_{tot}', 'mass in tank 1, 2, \\(i\\); total mass', 'm_1 | m_2 | m_i | m_{tot}'),
 S('P_1,\\ P_2,\\ P_i,\\ P_f,\\ P_{sat}', 'pressure in tank 1, 2, \\(i\\); final pressure; saturation pressure', 'P_1 | P_2 | P_i | P_f | P_{sat}'),
 S('T_1,\\ T_2,\\ T_3,\\ T_i,\\ T_f,\\ T_{final}', 'temperature of stream/tank 1, 2, 3, \\(i\\); final temperature', 'T_1 | T_2 | T_3 | T_i | T_f | T_{final}'),
 S('T_{room},\\ T_{coffee},\\ T_{sat}', 'room temperature; coffee temperature; saturation temperature', 'T_{room} | T_{coffee} | T_{sat}'),
 S('U_1,\\ U_2,\\ u_1,\\ u_2', 'internal energy (per kg) at state 1, 2', 'U_1 | U_2 | u_1 | u_2'),
 S('Q_{net},\\ W_{net}', 'net heat in and net work out over the cycle', 'Q_{net} | W_{net}'),
 S('Q_a,\\ Q_b', 'heat for process (a) / (b)', 'Q_a | Q_b'),
 S('W_{AB},\\ W_{CD},\\ W_{in}', 'work in leg AB, leg CD; work put in', 'W_{AB} | W_{CD} | W_{in}'),
 S('C_p,\\ C_v,\\ c', 'specific heats (constant pressure, constant volume); specific heat of water', 'C_p | C_v | c'),
 S('k,\\ \\gamma', 'specific-heat ratio \\(c_p/c_v\\)', 'k | \\gamma'),
 S('R_u,\\ R_{air},\\ M,\\ M_{air},\\ N', 'universal gas constant; gas constant of air; molar mass (of air); number of moles', 'R_u | R_{air} | M | M_{air} | N'),
 S('F(P,T,v)', 'equation of state: the rule linking \\(P\\), \\(T\\), \\(v\\)', 'F'),
 S('A', 'piston area'), S('t', 'time'), S('x', 'quality (vapour mass fraction)'),
]
D['H1'] += [_pg,
 S('\\alpha', 'angle: slope angle, or the shear angle of the fluid element', '\\alpha'),
 S('\\delta a,\\ \\delta t', 'small distance moved by the top of the element; small time', '\\delta a | \\delta t'),
 S('\\delta m,\\ \\Delta m', 'small mass; change in mass', '\\delta m | \\Delta m'),
 S('\\Delta p,\\ p_{in},\\ p_{out}', 'pressure difference (inside − outside); pressure change', '\\Delta p | p_{in} | p_{out}'),
 S('\\Delta p_{bubble},\\ \\Delta p_{droplet}', 'pressure jump across a bubble / droplet surface', '\\Delta p_{bubble} | \\Delta p_{droplet}'),
 S('\\Delta U,\\ Q,\\ W', 'change in internal energy; heat in; work out (first law)', '\\Delta U | Q'),
 S('\\omega,\\ r', 'angular speed (rad/s) and radius of the shaft', '\\omega | r'),
 S('\\phi', 'small angle of the liquid surface at the wall'), S('\\Upsilon', 'surface tension (another symbol for \\(\\sigma\\))'),
 S('a,\\ b', 'side lengths of the block face', 'a | b'), S('B', 'buoyant force'),
 S('c', 'speed of sound \\(\\sqrt{E/\\rho}\\)'), S('D', 'diameter'), S('E', 'bulk modulus'),
 S('F,\\ F_n,\\ F_t', 'force (normal and tangential parts)', 'F | F_n | F_t'),
 S('F_{drive},\\ F_{visc},\\ F_{st}', 'driving force; viscous drag force; surface-tension force', 'F_{drive} | F_{visc} | F_{st}'),
 S('L,\\ L_{contact}', 'length (of the shaft, plate); length of the contact line', 'L | L_{contact}'),
 S('m', 'mass'), S('N', 'normal reaction'), S('n', 'flow index (power-law fluid)'), S('P', 'pulling force on the plate'),
 S('p,\\ p_v,\\ p_{surr}', 'pressure; vapour pressure; surrounding pressure', 'p | p_v | p_{surr}'),
 S('R,\\ R_g,\\ M_g', 'gas constant of this gas \\(=R_g/M_g\\) (universal constant ÷ molar mass); also a radius', 'R | R_g | M_g'),
 S('T', 'temperature'), S('t,\\ t_0', 'time; time constant', 't | t_0'),
 S('U,\\ u', 'speed of the moving plate; fluid velocity at height \\(y\\)', 'U | u'), S('y', 'distance across the gap'),
 S('v', 'specific volume'), S('V_1,\\ V_2', 'volume before and after', 'V_1 | V_2'),
 S('V_t,\\ V_{glycerine}', 'terminal speed (in glycerine)', 'V_t | V_{glycerine}'), S('W', 'weight'),
]
D['H2'] += [_pg,
 S('\\Delta,\\ \\Delta h_{new}', '"change in"; new manometer reading', '\\Delta | \\Delta h_{new}'),
 S('\\Delta A,\\ \\Delta F_n', 'small area and the normal force on it', '\\Delta A | \\Delta F_n'),
 S('\\delta x,\\ \\delta y,\\ \\delta z,\\ \\delta s', 'sides of the small wedge (into the page, horizontal, vertical, slanted)', '\\delta x | \\delta y | \\delta s'),
 S('\\Delta z_1,\\ \\Delta z_2,\\ \\Delta z_i,\\ \\Delta z_{12},\\dots', 'heights of the fluid layers (layer 1, 2, \\(i\\); between levels 1 and 2, …)', '\\Delta z_1 | \\Delta z_2 | \\Delta z_i | \\Delta z_{12} | \\Delta z_{23} | \\Delta z_{34} | \\Delta z_{45}'),
 S('z_1,\\dots,z_5,\\ z_i', 'heights of the layer boundaries', 'z_1 | z_2 | z_3 | z_4 | z_5 | z_i | z_{i+1}'),
 S('p_i,\\ p_{i+1}', 'pressure at boundary \\(i\\), \\(i+1\\)', 'p_i | p_{i+1}'),
 S('p_x,\\ p_y,\\ p_z,\\ p_s', 'pressure on the faces of the wedge (\\(x\\), \\(y\\), \\(z\\), slanted)', 'p_x | p_y | p_z | p_s'),
 S('p_{above},\\ p_{below},\\ p_{top},\\ p_{bottom},\\ p_{start},\\ p_{end}', 'pressure at the higher / lower point; at the start / end of the manometer chain', 'p_{above} | p_{below} | p_{top} | p_{bottom} | p_{start} | p_{end}'),
 S('p_{air},\\ P_{air},\\ p_{std}', 'air pressure (in the tank); standard atmospheric pressure', 'p_{air} | P_{air} | p_{std}'),
 S('\\theta,\\ L', 'tube angle and the reading along the tube', '\\theta | L'),
 S('A,\\ a', 'area of the well; area of the tube', 'A | a'),
 S('A_1,\\ A_2,\\ F_1,\\ F_2,\\ d_1,\\ d_2', 'area, force and diameter of the small and large piston', 'A_1 | A_2 | F_1 | F_2 | d_1 | d_2'),
 S('A_b,\\ F,\\ F_{bottom}', 'bottom area; force on the bottom', 'A_b | F | F_{bottom}'),
 S('b_1,\\ b_2', 'thickness of the oil / water layer', 'b_1 | b_2'), S('C', 'constant of integration'),
 S('F_n,\\ F_y,\\ F_z', 'normal force; force components', 'F_n | F_y | F_z'),
 S('F_B,\\ T', 'buoyant force; cable tension', 'F_B | T'),
 S('F_R,\\ F_{R_1},\\ F_{R_2}', 'resultant force (from the oil part, the water part)', 'F_R | F_{R_1} | F_{R_2}'),
 S('H', 'water level in the vessel'), S('h_1,\\ h_2,\\ h_3', 'depths / heights read off the figure', 'h_1 | h_2 | h_3'),
 S('O', 'centre of the curved surface'), S('V', 'volume'), S('W', 'weight of the wedge'),
 S('x', 'distance each gauge-fluid level moves'), S('y', 'unknown height of the water column'),
]
D['H3'] += [
 S('\\alpha', 'angle of a circular sector (or slope angle)'), S('\\phi', 'angle of the resultant from the horizontal \\(\\tan\\phi=F_V/F_H\\)'),
 S('\\bar x,\\ \\bar y', 'centroid position (\\(\\bar y\\) along the plane from the free surface)', '\\bar x | \\bar y'),
 S('\\Delta h', 'vertical depth step'), S('\\mu', 'friction coefficient'),
 S('A,\\ B,\\ C,\\ D,\\ G,\\ O', 'labelled points on the figure (\\(O\\): where the wall meets the surface, or the arc centre; \\(G\\): centre of the block)', 'B | C | G | O'),
 S('A_1,\\ A_2,\\ A_{proj}', 'area of the face (left, right); projected area on a vertical plane', 'A_1 | A_2 | A_{proj}'),
 S('a,\\ b,\\ B,\\ H,\\ L,\\ l', 'dimensions: horizontal projection; breadth (width) of the surface; length along the plane', 'a | b | H | L | l'),
 S('D,\\ d,\\ r', 'diameter; depth; radius', 'D | d | r'),
 S('F,\\ F_1,\\ F_2,\\dots', 'hydrostatic force on a face or part (1, 2; \\(AB\\), \\(BC\\), \\(OA\\); oil \\(o\\), water \\(w\\); triangle \\(t\\), uniform \\(u\\); plane \\(P\\))',
   'F | F_1 | F_2 | F_o | F_w | F_t | F_u | F_P | F_{AB} | F_{BC} | F_{OA}'),
 S('F_B,\\ F_f,\\ F_{f,max},\\ F_{back}', 'stop force at \\(B\\); friction force (its largest value); water force pushing back', 'F_B | F_f | F_{f,max} | F_{back}'),
 S('F_x,\\ F_y', 'force components', 'F_x | F_y'), S('F_{bottom},\\ F_{ceiling}', 'force on the bottom / ceiling of the tank', 'F_{bottom} | F_{ceiling}'),
 S('h,\\ h_1,\\ h_2,\\ h_o,\\ h_w', 'depth (of layer 1, 2; of the oil, of the water)', 'h | h_1 | h_2 | h_o | h_w'),
 S('h_e,\\ h_{eq}', 'equivalent extra depth that gives the gas/surface pressure \\(p/\\rho g\\)', 'h_e | h_{eq}'),
 S('h_{c1},\\ h_{c2},\\ h_{cp}', 'centroid depth of face 1, 2; depth of the centre of pressure', 'h_{c1} | h_{c2} | h_{cp}'),
 S('H_{max}', 'largest water level before the gate opens'),
 S('I,\\ I_O,\\ I_{GG},\\ I_{xx},\\ I_{xy}', 'second moment of area (about \\(O\\), about GG, about \\(x\\)); product of area', 'I | I_O | I_{GG} | I_{xx} | I_{xy}'),
 S('L_1,\\ L_2', 'wetted length on the right / left side', 'L_1 | L_2'),
 S('M,\\ M_{hinge}', 'moment (about the hinge)', 'M | M_{hinge}'),
 S('N,\\ U', 'normal reaction; uplift force under the base', 'N | U'), S('n', 'order of the moment of area'),
 S('p_0,\\ p_1,\\ p_2,\\ p_A,\\dots', 'pressure at the surface, at depth 1, 2, at points A, B, C, O, a, b, \\(i\\) (interface)', 'p_0 | p_1 | p_2 | p_A | p_a | p_B | p_b | p_C | p_i | p_O'),
 S('p_s,\\ p_{gas},\\ p_{air}', 'surface (surcharge) pressure; gas pressure; air pressure', 'p_s | p_{gas} | p_{air}'),
 S('p_{ave},\\ p_{max},\\ p_{min},\\ p_{top},\\ p_{bot}', 'average, largest, smallest pressure; at the top / bottom', 'p_{ave} | p_{max} | p_{min} | p_{top} | p_{bot} | p_{bottom}'),
 S('R', 'resultant force \\(\\sqrt{F_H^2+F_V^2}\\)'),
 S('s,\\ s_1,\\ s_2,\\ s_h', 'distance up the gate (to force 1, 2, to the hinge)', 's | s_1 | s_2 | s_h'),
 S('V,\\ V_{above}', 'volume (of fluid above the curved surface)', 'V | V_{above}'),
 S('W_1,\\ W_2,\\ W_F,\\ W_S,\\dots', 'weights: of the upper/lower part, the fluid, the shell, the air, the named region', 'W_1 | W_2 | W_F | W_S | W_{air} | W_{AOB} | W_{CADB} | W_{CDBO} | W_{water}'),
 S('\\overline{O}', 'the area named by the points with the bar', '\\overline{O}'),
 S("x,\\ y,\\ y',\\ z", 'axes; distance along the plane from the surface (\\(y\'\\): from the centroid axis); distance below the top', "x | y | z"),
 S('y_A,\\ y_{top},\\ z_R', 'depth of the resultant; position of the top edge; resultant position', 'y_A | y_{top} | z_R'),
]
D['H4'] += [
 S('\\alpha', 'angle of an inclined rope'), S('\\theta', 'tilt angle (of the timber or the boat)'),
 S('\\Delta h,\\ \\Delta T', 'change in draught; change in rope tension', '\\Delta h'),
 S('\\ell,\\ \\ell_{wet}', 'length of the stick; length under water', '\\ell | \\ell_{wet}'),
 S('A,\\ A_{wp}', 'cross-sectional area; waterplane area (area cut by the water surface)', 'A | A_{wp}'),
 S('a', 'acceleration (or height of the block, \\(h+a\\) = depth of its bottom face)'), S('F,\\ F_y', 'force; vertical components', 'F | F_y'),
 S('F_V,\\ F_{top},\\ F_{bottom},\\ F_{up},\\ F_{down}', 'vertical water forces (on surface 1, top, bottom); all forces up / down', 'F_V | F_{top} | F_{bottom} | F_{up} | F_{down}'),
 S('G,\\ B,\\ M,\\ K,\\ P', 'centre of gravity, centre of buoyancy, metacentre, keel (bottom), point on the line of action', 'G | B | K | P'),
 S("B'", 'new centre of buoyancy after a small tilt'),
 S('G,\\ G_{max}', 'cargo weight (largest that keeps the freeboard)', 'G_{max}', n=[], g=['g3']),
 S('H,\\ L', 'height of the body; depth to which it sinks', 'H | L'),
 S('h,\\ h_1,\\ h_2,\\ d,\\ d_0', 'depth of submergence (draught): before/after; when the rope is slack', 'h | h_1 | h_2 | d | d_0'),
 S('I,\\ I_{min}', 'second moment of the waterplane area (about the tipping axis)', 'I | I_{min}'),
 S('l,\\ b,\\ D', 'length, breadth, diameter of the waterplane', 'l | b | D'),
 S('k', 'apparent weight as a fraction of true weight'), S('M,\\ m', 'mass', 'M | m'), S('p', 'pressure'),
 S('R,\\ r', 'radius', 'R | r'), S('s', 'relative density of the body'),
 S('T_1,\\ T_2', 'tension in state 1, 2', 'T_1 | T_2'), S('U', 'upthrust (buoyant force)'),
 S('V_b,\\ V_{body},\\ V_{hull},\\ V_{sub}', 'volume of the body (hull); submerged volume', 'V_b | V_{body} | V_{hull} | V_{sub}'),
 S('V_{melt},\\ V_{river},\\ V_{sea}', 'volume of the melted ice; displaced volume in river / sea water', 'V_{melt} | V_{river} | V_{sea}'),
 S('W_1,\\ W_2,\\ W_c,\\ W_s,\\ W_{cyl},\\ W_{sph}', 'weights (state 1, 2; of the cylinder, of the sphere)', 'W_1 | W_2 | W_c | W_s | W_{cyl} | W_{sph}'),
 S('W_{app}', 'apparent weight \\(W-F_B\\)'), S('x', 'fraction of the body in water'), S('y', 'distance from the tilt axis'),
]
_uvw = S('u,\\ v,\\ w', 'velocity components along \\(x\\), \\(y\\), \\(z\\)', 'u | v | w')
_xyz = S('x,\\ y,\\ z', 'coordinate axes (position)', 'x | y | z')
_ijk = S('\\mathbf i,\\ \\mathbf j,\\ \\mathbf k', 'unit vectors along \\(x\\), \\(y\\), \\(z\\)', '\\mathbf i | \\mathbf j | \\mathbf k')
D['F1'] += [_uvw, _xyz, _ijk,
 S('\\vec r,\\ \\vec r_A', 'position vector (of particle A)', '\\vec r | \\vec r_A'), S('\\vec V', 'velocity vector', '\\vec V'),
 S('\\Delta u,\\ \\Delta y', 'velocity difference across a layer; layer thickness', '\\Delta u | \\Delta y'),
 S('\\Delta\\theta,\\ \\Delta t,\\ \\delta t', 'shear angle; small time', '\\Delta\\theta | \\Delta t | \\delta t'),
 S('\\theta', 'shear angle of the element'), S('\\Delta p,\\ \\Delta V', 'pressure rise from water hammer; change in velocity', '\\Delta p'),
 S('\\gamma', 'specific weight \\(\\rho g\\)'), S('A,\\ A_A,\\ A_B', 'cross-sectional area (at A, at B)', 'A | A_A | A_B'),
 S('V_A,\\ V_B,\\ V_1,\\ V_2', 'mean velocity at section A, B, 1, 2', 'V_A | V_B | V_1 | V_2'),
 S('Q,\\ Q_{crit}', 'volume flow rate (at the onset of turbulence)', 'Q | Q_{crit}'),
 S('V_{crit},\\ \\bar V_{crit}', 'critical (mean) velocity at the onset of turbulence', 'V_{crit} | \\bar V_{crit}'),
 S('M,\\ c', 'Mach number \\(V/c\\); speed of sound', 'M | c'),
 S('F,\\ m,\\ a', 'force = mass × acceleration', 'F | m | a'), g_,
 S('K,\\ n', 'consistency and flow index of a power-law fluid', 'K | n'), S('f', '"a function of"'),
 p_, S('p_0', 'pressure in the combustion chamber (supply)'), S('T', 'temperature'),
 S('R,\\ r,\\ u_{max}', 'pipe radius; distance from the axis; centre-line velocity', 'R | r | u_{max}'),
 S('s', 'distance along the flow'), S('t', 'time / tube wall thickness'), S('U', 'speed of the moving plate'),
]
_Asec = 'A_1 | A_2 | A_3 | A_e | A_i | A_n | A_p | A_{AB} | A_{BC} | A_{CD} | A_{hose} | A_{tank}'
_Vsec = 'V_e | V_i | V_n | V_p | V_{AB} | V_{BC} | V_{CD} | V_{CE} | V_{hose} | V_{nozzle} | V_{pipe} | V_j | V_o | V_{slit} | V_{surface}'
_Dsec = 'D_1 | D_2 | D_3 | D_j | D_p | D_{CE} | r_e'
_Qsec = 'Q_0 | Q_1 | Q_2 | Q_3 | Q_i | Q_{BC} | Q_{CD} | Q_{CE} | Q_{in} | Q_{out}'
D['F2'] += [_xyz,
 S('A_1,\\ A_2,\\dots', 'cross-sectional area at the named section (1, 2, 3; exit \\(e\\); nozzle \\(n\\); pipe \\(p\\); pipe \\(AB\\), …; hose; tank)', _Asec),
 S('V_e,\\ V_n,\\ V_p,\\dots', 'mean velocity at the named section (exit, nozzle, pipe, pipe \\(AB\\), …)', _Vsec),
 S('D_1,\\ D_2,\\dots,\\ r_e', 'diameter at the named section; exit radius', _Dsec),
 S('Q_1,\\ Q_2,\\dots,\\ Q_{in},\\ Q_{out}', 'volume flow rate in the named branch; total in, total out', _Qsec),
 S('V_i,\\ A_i,\\ i,\\ M,\\ N', 'velocity and area of inlet/outlet \\(i\\); number of inlets \\(M\\) and outlets \\(N\\)', 'i | M | N'),
 S('\\delta Q,\\ \\delta W,\\ E', 'small heat in, small work out; total energy of the system', '\\delta | \\delta W | E'),
 S('\\dot W,\\ \\dot W_{flow}', 'rate of work (power); weight flow rate \\(\\gamma Q\\)', '\\dot W | \\dot W_{flow}'),
 S('\\gamma', 'specific weight \\(\\rho g\\)'), g_, p_, S('h', 'depth below the free surface'),
 S('\\vec F,\\ \\vec a,\\ F_x,\\ a_x,\\dots', 'force and acceleration (vectors and components)', '\\vec F | \\vec a | F_x | F_y | F_z | a_x | a_y | a_z | F'),
 S('m,\\ m_{syst}', 'mass of the system', 'm | m_{syst}'), S('\\Delta t,\\ t', 'time interval; sheet thickness', '\\Delta t | t'),
 S('R', 'reaction from the support'), S('r', 'radius'), S('U', 'average velocity (other papers\' letter for \\(V\\))'),
]
D['F3'] += [S('A_1,\\ A_2,\\dots', 'cross-sectional area at the named section', _Asec), S('V_e,\\ V_n,\\ V_p,\\dots', 'mean velocity at the named section', _Vsec),
            S('D_1,\\ D_2,\\dots', 'diameter at the named section', _Dsec + ' | D'), S('Q_1,\\ Q_{in},\\ Q_{out},\\dots', 'volume flow rate (named branch; in, out)', _Qsec)]
D['F4'] += [S('A_1,\\ A_2,\\dots', 'cross-sectional area at the named section', _Asec), S('Q_1,\\ Q_2,\\ Q_3', 'volume flow rate in branch 1, 2, 3', _Qsec)]
D['F3'] += [
 S('\\Delta', '"change in"'), S('\\Delta E,\\ E_1,\\ E_2', 'energy of the slug (change; at end 1, 2)', '\\Delta E | E_1 | E_2'),
 S('\\Delta W,\\ W,\\ W_1,\\ W_2', 'work done on the slug (by the fluid behind, ahead)', '\\Delta W | W | W_1 | W_2'),
 S('K,\\ K_1,\\ K_2', 'kinetic energy (at end 1, 2)', 'K | K_1 | K_2'),
 S('F,\\ F_1,\\ F_2', 'pressure force (behind, ahead)', 'F | F_1 | F_2'), S('m,\\ a', 'mass; acceleration', 'm | a'),
 S('x_1,\\ x_2', 'distance moved by the left / right end of the slug', 'x_1 | x_2'),
 S('h_1,\\ h_2,\\ y,\\ y_1,\\ y_2', 'height above the datum (at end/point 1, 2)', 'h_1 | h_2 | y | y_1 | y_2'),
 S('z_0,\\ z_1,\\ z_2,\\ z_3,\\ z_s,\\ z_j', 'height of point 0, 1, 2, 3, the surface, the jet', 'z_0 | z_1 | z_2 | z_3 | z_s | z_j'),
 S('v,\\ v_1,\\ v_2,\\ U,\\ u', 'flow speed (at 1, 2); starting speed in \\(v^2=u^2-2gs\\)', 'v | v_1 | v_2 | U | u'),
 S('V_{jet},\\ A_{jet},\\ A_{pipe},\\ A_{slit}', 'jet speed; jet, pipe and slit areas', 'V_{jet} | A_{jet} | A_{pipe} | A_{slit}'),
 S('p_i,\\ p_n,\\ p_p,\\ p_s,\\ p_{exit},\\ p_{pipe}', 'pressure at the interface, nozzle, pipe, surface, exit', 'p_i | p_n | p_p | p_s | p_{exit} | p_{pipe}'),
 S('h_{oil},\\ H_{oil}', 'depth of the oil layer', 'h_{oil} | H_{oil}'),
 S('Q_{ideal},\\ Q_{actual}', 'flow rate from Bernoulli; real flow rate \\(C_dQ_{ideal}\\)', 'Q_{ideal} | Q_{actual}'),
 S('Q_{induced},\\ Q_{entrained}', 'air drawn in by the jet', 'Q_{induced} | Q_{entrained}'),
 S('\\Delta y,\\ \\ell', 'depth of the hole; unknown height', '\\Delta y | \\ell'), S('\\theta', 'launch angle of the jet'),
 S('R', 'radius of the disc'), S('s', 'distance travelled'), S('t', 'time'), S('x', 'horizontal distance from the tank wall'),
]
D['F4'] += [_xyz,
 S('\\alpha', 'angle of attack of the aerofoil'), S('\\beta', 'angle the jet is turned through'), S('\\Delta', '"change in"'),
 S('\\Delta t,\\ t', 'time', '\\Delta t | t'), S('\\gamma', 'specific weight \\(\\rho g\\)'),
 S('\\vec F,\\ \\vec R', 'force vector; reaction (force to hold the device)', '\\vec F | \\vec R'),
 S('a,\\ a_x,\\ a_y,\\ a_z,\\ u,\\ v', 'acceleration (components); starting and final speed in \\(v^2=u^2-2as\\)', 'a | a_x | a_y | a_z | u | v'),
 S('A_0,\\ A_{jet}', 'jet area at the nozzle; jet area', 'A_0 | A_{jet}'),
 S('b', 'channel width'), S('c', 'chord length of the aerofoil'), S('C,\\ C_L,\\ C_{L,max}', 'force coefficient; lift coefficient (its largest value)', 'C | C_L | C_{L,max}'),
 S('C_d,\\ C_v', 'discharge and velocity coefficients', 'C_d | C_v'), S('D', 'diameter'),
 S('E_s,\\ E_{s,min}', 'specific energy of the channel flow (its smallest value)', 'E_s | E_{s,min}'),
 S('F,\\ F_A,\\ F_n,\\ F_s,\\ F_z', 'force (anchoring force; normal and along-plate components)', 'F | F_A | F_n | F_s | F_z'),
 S('F_L', 'lift force'), S('F_R,\\ F_{Rx},\\ F_{Rz},\\ F_{Az},\\ F_{bolts}', 'reaction force (and its components); anchor force; force on the bolts', 'F_R | F_{Rx} | F_{Rz} | F_{Az} | F_{bolts}'),
 S('f,\\ L,\\ K', 'friction factor; pipe length; loss coefficient', 'f | L | K'),
 S('H,\\ H_1,\\ H_2', 'total head (at section 1, 2)', 'H | H_1 | H_2'), S('h', 'height risen by the jet'),
 S('m,\\ m_e', 'mass (of the bend\'s contents)', 'm | m_e'), S('N', 'scale reading (normal force)'),
 S('n,\\ s', 'axes normal to and along the plate', 'n | s'), S('P_a,\\ P_b', 'power in case (a) / (b)', 'P_a | P_b'),
 S('R,\\ R_n,\\ R_z', 'reaction from the support (normal and vertical components)', 'R | R_n | R_z'), S('U', 'flow speed (other letter for \\(V\\))'),
 S('V_x,\\ V_y,\\ V_n,\\ V_s,\\ V_c,\\ V_{stall}', 'velocity components (along \\(x\\), \\(y\\), normal, along the plate); critical velocity; stall speed', 'V_x | V_y | V_n | V_s | V_c | V_{stall} | V_{x,out} | V_{y,out} | V_{y,in} | V_{x,in}'),
 S('W,\\ W_n,\\ W_t,\\ W_w,\\ W_{jet},\\ W_{tank},\\ W_{water}', 'weights (of the nozzle, tank, water, jet)', 'W | W_n | W_t | W_w | W_{jet} | W_{tank} | W_{water} | w'),
 S('y,\\ y_2,\\ y_c,\\ y_{alt}', 'water depth (downstream, critical, alternate depth)', 'y | y_2 | y_c | y_{alt}'),
 S('z,\\ z_1,\\ z_2', 'height above the datum (at section 1, 2)', 'z | z_1 | z_2'),
]
D['F4'] += [g_]
D['PREV'] += [
 S('\\dot W_{in},\\ W_{in},\\ W_{net}', 'power / work put in; net work out', '\\dot W_{in} | W_{in} | W_{net}'),
 S('Q_{in},\\ Q_{out}', 'heat added; heat rejected', 'Q_{in} | Q_{out}'), S('f', 'fraction (e.g. of the ideal COP achieved)'),
 S('\\gamma_w,\\ \\gamma_{body}', 'specific weight of water / of the body', '\\gamma_w | \\gamma_{body}'),
 S('\\theta', 'tilt angle'), S('G,\\ B,\\ M,\\ K', 'centre of gravity, centre of buoyancy, metacentre, keel', 'G | B | M | K'),
 S('I', 'second moment of the waterplane area'), S('l,\\ b,\\ h,\\ d', 'length, breadth, height, draught', 'l | b | h | d'),
 S('D,\\ r', 'diameter, radius', 'D | r'), S('P,\\ V', 'pressure, volume', 'P | V'), S('k', 'specific-heat ratio'),
 S('p_{atm}', 'atmospheric pressure'),
]
D['T1'] += [S('KE', 'kinetic energy', 'K')]
