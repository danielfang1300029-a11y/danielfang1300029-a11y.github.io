# MECH2413 Engineering Mechanics symbol dictionary (see README)
import re
def LEC(name):
    m = re.match(r'(?:note|guide)-([CcDdSs]\d[ab]?|[Cc]x)\.html$', name)
    if m:
        k = m.group(1)
        k = k[0].upper() + k[1:]
        return {'C2a': 'C2', 'C2b': 'C2', 'Cx': 'C2'}.get(k, k)
    if name == 'guide-prev.html': return 'PREV'
    return None

V = lambda L: r'\\vb\s*\{?\s*' + L + r'\b'
x_  = ('x', 'distance along the beam from the chosen origin', sym('x'), 'm')
F_  = ('F', 'an applied (point) force', sym('F', '_'), 'm')
M_  = ('M', 'bending moment: the turning effect carried across a cut', sym('M', '_'), 'm')
V_  = ('V', 'shear force: the sideways force carried across a cut', sym('V'), 'm')
q_  = ('q(x),\\ q_0', 'distributed load per unit length (\\(q_0\\): its peak or constant value)', r'(?<![A-Za-z\\])q(?![A-Za-z])|q_0|q_\{0', 'm')
l_  = ('l,\\ L', 'length of the beam or member', sym('l') + '|' + sym('L'), 'm')
R_  = ('R', 'resultant force (one force replacing a spread load or several forces)', sym('R', '_'), 'm')
Ax  = ('A_x,\\ A_y,\\ M_A', 'support reactions at \\(A\\): horizontal, vertical, and a moment (fixed end)', r'A_[xyVH]|M_A|B_y|A_\{[xy]', 'm')
xc  = ('x_c,\\ y_c', 'centroid / centre of gravity coordinates', r'[xyz]_c\b|[xyz]_\{c', 'm')
Sig = ('\\sum', 'add up (all forces, or all moments about one point)', r'\\sum', 'm')
mac = ('\\langle x-a\\rangle', 'Macaulay bracket: \\(0\\) when \\(x\\lt a\\), \\(x-a\\) when \\(x\\ge a\\)', r'\\langle|\[x\s*-', 'm')
sx  = ('\\sigma_x,\\ \\sigma_y', 'normal stresses on the \\(x\\) and \\(y\\) faces (+ tension)', r'\\sigma_[xy]|\\sigma_\{[xy]', 'm')
txy = ('\\tau_{xy}', 'shear stress on the element', r'\\tau_\{?xy', 'm')
s12 = ('\\sigma_1,\\ \\sigma_2', 'principal stresses: largest and smallest normal stress, where shear is zero', r'\\sigma_\{?[12]\b|\\sigma_\{?[12]\}', 'm')
tmx = ('\\tau_{\\max}', 'maximum shear stress (radius of Mohr\'s circle)', r'\\tau_\{\\max|\\tau_\{\\rm max|\\tau_\{max', 'm')
th  = ('\\theta', 'angle the element (or plane) is turned through', r'\\theta', 'm')
thp = ('\\theta_p', 'principal angle: turn that removes the shear', r'\\theta_\{?p', 'm')
eps = ('\\varepsilon', 'normal strain: stretch per unit length', r'\\varepsilon', 'm')
gam = ('\\gamma', 'shear strain: change of a right angle (radians)', r'\\gamma', 'm')
E_  = ('E', 'Young\'s modulus: stiffness in tension', sym('E', '_'), 'm')
nu  = ('\\nu', 'Poisson\'s ratio: sideways shrink per unit stretch', r'\\nu', 'm')
G_  = ('G', 'shear modulus \\(=E/2(1+\\nu)\\)', sym('G', '_'), 'm')
I_  = ('I,\\ I_y,\\ I_z', 'second moment of area: how strongly the cross-section resists bending', r'I_\{?[yzp]|' + sym('I'), 'm')
z_  = ('z', 'distance from the neutral axis (+ one side, − the other)', sym('z'), 'm')
sb  = ('\\sigma=Mz/I', 'bending stress at distance \\(z\\) from the neutral axis', r'\\sigma\s*=\s*-?\\?f?r?a?c?\{?M', 'm')
w_  = ('w(x)', 'deflection of the beam at \\(x\\)', sym('w', '_'), 'm')
wp  = ("w',\\ w''", 'slope and curvature of the deflected beam', r"w'|w\^\{?\\prime|\\frac\{d\^?2?w", 'm')
EI  = ('EI', 'flexural rigidity: how hard the beam is to bend', r'\bEI\b|E\s*I(?![a-z])', 'm')
C_  = ('C_1,\\ C_2,\\dots', 'integration constants, fixed by the boundary conditions', r'C_\{?[1-4]', 'm')
T_  = ('T', 'torque in the shaft', sym('T', '_'), 'm')
J_  = ('J', 'polar moment of area: resistance of the section to twisting', sym('J', '_'), 'm')
r_  = ('r', 'radius', sym('r', '_'), 'm')
phi = ('\\varphi', 'angle of twist of the shaft', r'\\varphi|\\phi', 'm')
tau = ('\\tau', 'shear stress', r'\\tau(?!_\{?xy)', 'm')
p_  = ('p', 'internal (gauge) pressure', sym('p'), 'm')
t_  = ('t', 'wall thickness', sym('t'), 'm')
sh  = ('\\sigma_h,\\ \\sigma_\\theta', 'hoop stress: around the circumference \\(=pr/t\\)', r'\\sigma_\{?(h|\\theta)', 'm')
sl  = ('\\sigma_l,\\ \\sigma_x', 'longitudinal stress: along the axis \\(=pr/2t\\)', r'\\sigma_\{?(l|L|x)\b', 'm')
eta = ('\\eta', 'joint efficiency (weld or rivet line)', r'\\eta', 'm')
# dynamics
m_  = ('m', 'mass', sym('m', '_'), 'm')
v_  = ('v', 'speed (or velocity)', sym('v', '_'), 'm')
a_  = ('a', 'acceleration', sym('a', '_'), 'm')
s_  = ('s', 'distance travelled along the path', sym('s', '_'), 'm')
tt  = ('t', 'time', sym('t'), 'm')
g_  = ('g', 'gravitational acceleration \\(9.81\\ \\mathrm{m/s^2}\\)', sym('g'), 'm')
N_  = ('N', 'normal reaction force', sym('N', '_'), 'm')
mu  = ('\\mu', 'friction coefficient', r'\\mu', 'm')
at  = ('a_t,\\ a_n', 'tangential (speed changing) and normal (direction changing, \\(v^2/\\rho\\)) acceleration', r'a_\{?[tn]\b|a_\{?[tn]\}', 'm')
rho = ('\\rho', 'radius of curvature of the path', r'\\rho', 'm')
kd  = ('k', 'drag constant (drag \\(=kv\\) or \\(kv^2\\))', sym('k'), 'm')
VT  = ('v_T', 'terminal speed: where the net force becomes zero', r'[vV]_T|[vV]_\{T', 'm')
w2  = ('\\omega,\\ \\alpha', 'angular velocity and angular acceleration of a body', r'\\omega|\\alpha', 'm')
vB  = ('\\mathbf v_{B/A}', 'velocity of \\(B\\) relative to \\(A\\) \\(=\\boldsymbol\\omega\\times\\mathbf r_{B/A}\\)', r'_\{?[A-Z]/[A-Z]', 'm')
rv  = ('\\mathbf r', 'position vector', V('r'), 'm')
IG  = ('I_G,\\ I_O', 'mass moment of inertia about the centre of mass / about \\(O\\)', r'I_\{?[GO]', 'm')
MI  = ('I', 'mass moment of inertia', sym('I'), 'm')
vex = ('v_{ex}', 'exhaust speed of the gas relative to the rocket', r'v_\{?ex|V_\{?ex|v_\{\\rm ex|v_e\b', 'm')
Dv  = ('\\Delta v', 'speed gained in a burn \\(=v_{ex}\\ln(M_0/M_f)\\)', r'\\Delta\s*[vV]', 'm')
M0  = ('M_{ini},\\ M_{fi}', 'rocket mass at the start and end of a burn', r'M_\{?(ini|fi|0|f\b|\\rm)|m_0', 'm')
mdot= ('\\dot m', 'mass flow rate of the exhaust', r'\\dot\s*\{?m', 'm')
Fth = ('F_{th}', 'thrust', r'F_\{?th|F_\{\\rm th', 'm')
eps2= ('\\varepsilon', 'orbit eccentricity: 0 circle, 0–1 ellipse, 1 parabola (escape)', r'\\varepsilon', 'm')
rp  = ('r_p,\\ r_a', 'perigee and apogee radius (closest and farthest from Earth\'s centre)', r'r_\{?[pa]\b|r_\{?[pa]\}', 'm')
RE  = ('R_E', 'Earth\'s radius', r'R_\{?E', 'm')
Vp  = ('V_p,\\ V_a', 'speed at perigee and at apogee', r'V_\{?[pa]\b|V_\{?[pa]\}', 'm')
psi = ('\\psi', 're-entry path angle (from the vertical)', r'\\psi', 'm')
Hsc = ('H', 'scale height of the atmosphere: \\(\\rho=\\rho_0e^{-y/H}\\)', sym('H'), 'm')
CD  = ('C_D', 'drag coefficient', r'C_\{?D', 'm')
wn  = ('\\omega_n', 'natural frequency', r'\\omega_\{?n', 'm')
# control
s__ = ('s', 'Laplace variable: turns derivatives into multiplication', sym('s'), 'm')
Gs  = ('G(s)', 'plant transfer function (output ÷ input)', r'G\(s\)|G_\{?[pd]?\}?\(s\)', 'm')
Dc  = ('D(s),\\ D_c(s)', 'controller transfer function', r'D_?c?\(s\)|D_\{c\}\(s\)|C\(s\)', 'm')
Hs  = ('H(s)', 'feedback (sensor) transfer function', r'H\(s\)', 'm')
Ls  = ('L(s)', 'loop transfer function \\(=D_cGH\\)', r'L\(s\)', 'm')
Ts  = ('T(s)', 'closed-loop transfer function \\(=L/(1+L)\\) for unity feedback', r'T\(s\)', 'm')
RY  = ('R,\\ Y,\\ E', 'reference (target), output, and error \\(E=R-Y\\)', sym('R') + '|' + sym('Y') + '|' + sym('E'), 'm')
Kp  = ('K_p,\\ K_i,\\ K_d', 'proportional, integral and derivative gains', r'K_\{?[PIDpid]\b|k_\{?[pIiDd]\b|K_\{?[PIDpid]\}|k_\{?[pIiD]\}', 'm')
K_  = ('K', 'loop gain (the knob being turned)', sym('K', '_'), 'm')
zet = ('\\zeta', 'damping ratio: 0 no damping, 1 critical', r'\\zeta', 'm')
wn2 = ('\\omega_n', 'natural frequency of the closed loop', r'\\omega_\{?n', 'm')
sig = ('\\sigma', 'decay rate \\(\\zeta\\omega_n\\) (real part of the poles)', r'\\sigma', 'm')
wd  = ('\\omega_d', 'damped frequency \\(\\omega_n\\sqrt{1-\\zeta^2}\\)', r'\\omega_\{?d', 'm')
ess = ('e_{ss}', 'steady-state error', r'e_\{?ss|e_\{\\rm ss|e_\{\\infty', 'm')
Kv  = ('K_v', 'velocity error constant \\(=\\lim_{s\\to0}sL(s)\\)', r'K_\{?v|K_\{\\rm vel', 'm')
tau2= ('\\tau,\\ T', 'time constant (63% of the way)', r'\\tau|' + sym('T'), 'm')
u_  = ('u', 'controller output (actuator command)', sym('u'), 'm')
e_  = ('e', 'error = target − measured', sym('e'), 'm')
j_  = ('j', '\\(\\sqrt{-1}\\)', sym('j'), 'm')
Mp  = ('M_p,\\ t_r,\\ t_s', 'overshoot, rise time, settling time', r'M_\{?p|t_\{?[rsp]\b', 'm')

D = {
 'S1': [Sig, F_, R_, Ax, M_, xc, q_, l_, x_, th],
 'S2': [x_, V_, M_, q_, Ax, F_, l_, mac, C_, Sig],
 'S3': [sx, txy, s12, tmx, th, thp, eps, gam, E_, nu, G_, x_],
 'S4': [I_, z_, M_, sb, xc, r_,
        ('A', 'cross-sectional area', sym('A'), 'm'),
        ('b,\\ h', 'breadth and height of a rectangular section', sym('b') + '|' + sym('h'), 'm')],
 'S5': [w_, wp, EI, M_, x_, q_, C_, l_, mac, F_],
 'S6': [T_, J_, r_, phi, tau, G_, l_,
        ('d', 'shaft diameter', sym('d'), 'm')],
 'S7': [p_, r_, t_, sh, sl, tmx, eps, E_, nu, eta, th],
 'D1': [m_, v_, a_, s_, tt, g_, N_, mu, at, rho, kd, VT, th, CD],
 'D2': [w2, vB, rv, IG, MI, m_, a_, v_, r_,
        ('\\mathbf{\\hat i},\\ \\mathbf{\\hat j},\\ \\mathbf{\\hat k}', 'unit vectors along \\(x,y,z\\)', r'\\hat', 'm')],
 'D3': [m_, vex, Dv, M0, mdot, Fth, g_, tt, eps2, rp, RE, Vp, psi, Hsc, CD],
 'C1': [e_, u_, RY, Kp, K_, tau2, zet, wn2, Mp],
 'C2': [s__, Gs, Dc, Hs, Ls, Ts, RY, Kp, K_, zet, wn2, sig, wd, ess, Kv, j_, Mp],
}
D['PREV'] = [m_, tt, wn, w2, eps2, rp, RE, Vp, psi, Hsc, CD, g_, vex, Dv]

_sg = ('\\sigma', 'normal stress = force ÷ area (+ tension, − compression)', r'\\sigma(?!_)', 'm')
_Nx = ('N', 'axial (normal) force in the member', sym('N', '_'), 'm')
_A  = ('A', 'cross-sectional area', sym('A', '_'), 'm')
_sa = ('\\sigma_{\\text{allow}}', 'allowable stress: the most the material may safely carry', r'\\sigma_\{\\text\{allow', 'm')
D['S3'] = [_sg, _Nx, _A, _sa] + D['S3']
D['S5'] = D['S5'] + [z_, I_]
