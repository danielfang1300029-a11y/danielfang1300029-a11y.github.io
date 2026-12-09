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
