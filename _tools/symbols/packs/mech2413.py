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


def _trx(tok):
    """regex matching one symbol exactly as written in TeX (base, optional modifier, optional subscript)"""
    import re as _re
    if '_' in tok:
        b, sub = tok.split('_', 1)
        sub = sub[1:-1] if sub.startswith('{') and sub.endswith('}') else sub
        sb = _re.escape(sub).replace('\\ ', r'\s*')
        tail = r'\s*_\s*(?:\{\s*' + sb + r'\s*\}' + ('|' + sb + r'(?![A-Za-z0-9])' if len(sub) == 1 or sub.startswith('\\') else '') + ')'
    else:
        b, tail = tok, r"(?![A-Za-z_])"
    bb = _re.escape(b).replace('\\ ', r'\s*\{?\s*')
    if b[0].isalpha(): bb = r'(?<![A-Za-z\\_^])' + bb
    elif b.startswith('\\') and ' ' not in b: bb = bb + r'(?![A-Za-z])'
    return bb + (r'\}?' if ' ' in b else '') + tail
def S(tex, meaning, toks=None, n=None, g=None):
    """entry from a list of symbols (space-separated tokens joined by ' | '); n = note sections, g = guide sections"""
    if toks is None:
        parts = [x.strip() for x in re.split(r',\s*(?:\\\s)?', tex) if x.strip()]
        toks = ' | '.join(x for x in parts if x not in ('\\dots', '\\ldots'))
    rx = '|'.join(_trx(t.strip()) for t in toks.split(' | '))
    return (tex, meaning, rx, 'm', n, g)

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

# ===== 17 Dec 2026: every symbol on screen defined (audit.py) =====
ORB, RE2 = ['p1'], ['p2']
NOTORB = [f's{i}' for i in range(0, 20)]
Dv = S('\\Delta v', 'a change in speed: in a derivation, the tiny gain during \\(\\Delta t\\); over a whole burn, \\(\\Delta v=v_{ex}\\ln(M_{ini}/M_{fi})\\)', '\\Delta v | \\Delta V')
M0 = S('M_{ini},\\ M_{fi}', 'rocket mass at the start and at the end of a burn (papers also write \\(M_0,M_1\\), \\(M_i,M_f\\), \\(m_0,m_f\\), \\(M_{initial},M_{final}\\))',
       'M_{ini} | M_{fi} | M_0 | M_1 | M_i | M_f | m_0 | m_f | M_{initial} | M_{final}')
D['D3'] = [S('p', 'momentum of the system = mass × velocity, added over everything inside it', n=NOTORB, g=None),
           S('p', 'air pressure', n=RE2, g=[]),
           S('M', 'mass of the rocket right now (structure + fuel still on board); it falls as fuel burns', 'M | M(t)'),
           S('\\Delta m', 'small mass of exhaust thrown out during the short time \\(\\Delta t\\)'),
           S('\\Delta M', 'change in the rocket\'s mass during \\(\\Delta t\\) (negative: \\(\\Delta M=-\\Delta m\\))'),
           S('\\Delta t', 'a short time interval'),
           S('\\Delta', '"change in": value after − value before'),
           S('v', 'velocity of the rocket (upward +) at time \\(t\\)', n=NOTORB, g=None),
           S('v', 'speed of the craft along its path', n=ORB + RE2, g=[]),
           S('v_{ini},\\ v_{fi}', 'rocket speed at the start and at the end of a burn (also written \\(v_i,v_f\\), \\(v_{initial},v_{final}\\))',
             'v_{ini} | v_{fi} | v_i | v_f | v_{initial} | v_{final}', n=NOTORB, g=None),
           S('v_b', 'burnout speed: speed when the fuel runs out'),
           S('t_b', 'burn time: how long the engine fires'),
           S('v_0,\\ v_1,\\ v_2', 'rocket speed at the start (\\(v_0\\)) and at the end of burn or stage 1, 2', 'v_0 | v_1 | v_2', n=NOTORB, g=None),
           S('v_0', 'entry speed at the top of the atmosphere (papers: \\(v_i\\), \\(V_{initial}\\), \\(v_o\\))', 'v_0 | v_i | V_{initial} | v_o', n=RE2, g=[]),
           S('\\dot v,\\ a', 'acceleration of the rocket \\(=\\mathrm dv/\\mathrm dt\\)', '\\dot v | a', n=NOTORB, g=None),
           S('\\dot M', 'rate of change of the rocket\'s mass \\(=\\mathrm dM/\\mathrm dt\\) (negative: \\(\\dot M=-\\dot m\\))'),
           S('a_0', 'the constant acceleration the rocket is required to keep'),
           S('a_B', 'acceleration of the rocket at burnout'),
           S('F', 'net external force on the body', n=NOTORB, g=None),
           S('\\mathbf F,\\ \\mathbf v,\\ \\mathbf I', 'force vector, velocity vector, and impulse \\(\\mathbf I=\\int\\mathbf F\\,\\mathrm dt\\) = change of momentum', '\\vb F | \\vb v | \\vb I'),
           S('I', 'impulse: force × time it acts = change of momentum', 'I', n=['s3', 's11', 's12', 's14'], g=[]),
           S('I', 'mass moment of inertia (formula-sheet line \\(I=\\int r^2\\mathrm dm\\))', 'I', n=['s0'], g=['g0']),
           S('r', 'distance from the axis (in \\(I=\\int r^2\\mathrm dm\\))', n=['s0'], g=['g0']),
           S('t_1,\\ t_2', 'start and end times of the interval', 't_1 | t_2'),
           S('\\mathbf u,\\ u', 'velocity (speed) of the leaving mass relative to the body', '\\vb u | u', n=['s8'], g=['D3-5']),
           S('u', 'shorthand \\(u=Be^{-y/H}\\) used to find the peak deceleration', n=RE2, g=[]),
           S('m_{fuel}', 'mass of fuel burned'),
           S('m_s,\\ m_{sh}', 'mass of the satellite and of the released shell', 'm_s | m_{sh}'),
           S('V,\\ V\'', 'velocity of the satellite (and shell) before and after the release', 'V', g=['D3-5'], n=[]),
           S('P', 'payload mass'),
           S('k', 'stage number (stage \\(k=1,2,\\dots\\))'),
           S('R_1,\\ R_2', 'mass ratio \\(M_{ini}/M_{fi}\\) of stage 1, stage 2', 'R_1 | R_2'),
           S('F_1,\\ S_1', 'fuel and structure given to stage 1 (the rest goes to stage 2)', 'F_1 | S_1'),
           S('x,\\ y', 'horizontal and vertical axes of the graph \\(y=\\ln x\\)', 'x | y', n=['s6'], g=[]),
           S('e', 'Euler\'s number \\(\\approx2.718\\) (base of natural logarithms)'),
           # orbits (previous syllabus, note p1)
           S('G', 'universal gravitational constant \\(6.67\\times10^{-11}\\ \\mathrm{m^3/(kg\\,s^2)}\\)', n=ORB, g=[]),
           S('M_E', 'mass of the Earth', n=ORB, g=[]),
           S('m', 'mass of the satellite', n=ORB, g=[]),
           S('F', 'gravitational pull on the satellite', n=ORB, g=[]),
           S('r', 'distance from the Earth\'s centre to the satellite', 'r | r\'', n=ORB, g=['D3-2']),
           S('\\mu', 'gravitational parameter \\(\\mu=gR_E^2\\) (one number for Earth\'s pull)', n=ORB, g=[]),
           S('V,\\ V_0', 'satellite speed; \\(V_0\\) at burnout (perpendicular to the radius)', 'V | V_0', n=ORB, g=['D3-2']),
           S('r_0', 'radius at burnout', n=ORB, g=[]),
           S('r_1,\\ r_2', 'radii of the inner and outer circular orbits', 'r_1 | r_2', n=ORB, g=[]),
           S('V_c', 'circular-orbit speed \\(\\sqrt{gR_E^2/r}\\)', n=ORB, g=[]),
           S('V_{c1},\\ V_{c2}', 'circular speeds on the inner and outer orbits', 'V_{c1} | V_{c2}', n=ORB, g=[]),
           S('V_{esc}', 'escape speed: just enough to never come back \\(=\\sqrt2\\,V_c\\)', n=ORB, g=[]),
           S('V_{pt},\\ V_{at}', 'perigee and apogee speeds on the transfer ellipse', 'V_{pt} | V_{at}', n=ORB, g=[]),
           S('\\varepsilon_t,\\ a_t', 'eccentricity and semi-major axis of the transfer ellipse', '\\varepsilon_t | a_t', n=ORB, g=[]),
           S('a,\\ b', 'semi-major and semi-minor axes of the ellipse', 'a | b', n=ORB, g=[]),
           S('A', 'area swept by the radius line', n=ORB, g=[]),
           S('h', 'angular momentum per unit mass \\(=rV_\\perp\\)', n=ORB, g=[]),
           S('V_\\perp', 'part of the velocity perpendicular to the radius', 'V_{perp}', n=ORB, g=[]),
           S('T', 'period: time for one full orbit', n=ORB, g=[]),
           S('\\theta', 'angle around the orbit, measured at Earth\'s centre from perigee', n=ORB, g=[]),
           S('W', 'work done by gravity', n=ORB, g=[]),
           S('a_n,\\ \\rho', 'normal (centripetal) acceleration and radius of curvature', 'a_n | \\rho', n=ORB, g=[]),
           # re-entry (previous syllabus, note p2)
           S('\\rho', 'air density at the craft\'s height', n=RE2, g=['D3-5']),
           S('\\rho_0', 'air density at sea level (\\(1.225\\ \\mathrm{kg/m^3}\\))', n=RE2, g=[]),
           S('y,\\ y\'', 'height above sea level (\\(y\'\\): the same height as an integration variable)', 'y', n=RE2, g=[]),
           S('s', 'distance travelled along the path', n=RE2, g=[]),
           S('F_D', 'drag force', n=RE2, g=[]),
           S('A', 'frontal area facing the flow', n=RE2, g=['D3-5']),
           S('c', 'drag constant: drag \\(=c\\rho v^2\\), \\(c=\\tfrac12C_DA\\)', n=RE2, g=[]),
           S('B', 'ballistic parameter \\(C_D\\rho_0AH/(m\\cos\\psi)\\)', n=RE2, g=[]),
           S('m', 'mass of the craft', n=RE2, g=[]),
           S('|a|,\\ |a|_{max}', 'size of the deceleration, and its peak value', 'a | a_{max} | a_{limit}', n=RE2, g=['gold']),
           S('y_{a,max},\\ v_{a,max}', 'height and speed at the moment of peak deceleration', 'y_{a,max} | v_{a,max}', n=RE2, g=[]),
           S('f(u),\\ f\'(u)', 'helper function \\(ue^{-2u}\\) and its derivative', 'f', n=RE2, g=[]),
           S('\\gamma', 'entry angle measured from the horizontal \\(=90°-\\psi\\)', n=RE2, g=[]),
           S('R', 'gas constant of air, \\(287\\ \\mathrm{J/(kg\\,K)}\\)', n=RE2, g=[]),
           S('T', 'air temperature (kelvin)', n=RE2, g=[]),
           S('R_{nose}', 'nose radius of the craft', n=RE2, g=[]),
          ] + [m_, vex, Dv, M0, mdot, Fth, g_, tt, eps2, rp, RE, Vp, psi, Hsc, CD]

VIB = ['p1']
D1N = [f's{i}' for i in range(0, 20)]
D['D1'] = [
 S('m', 'mass of the body'), S('v,\\ V', 'speed (or velocity) of the body', 'v | V | V(t)'),
 S('a', 'acceleration of the body', n=D1N, g=None),
 S('s', 'distance (position) along the path, from the chosen origin'),
 S('t', 'time'), g_, S('N', 'normal reaction force (perpendicular to the surface)'),
 S('\\mu,\\ \\mu_s,\\ \\mu_k', 'friction coefficient (static: before slipping; kinetic: while sliding)', '\\mu | \\mu_s | \\mu_k | \\mu_{\\min}', n=[x for x in D1N if x not in ('s13', 's18')], g=None),
 S('\\mu', 'dynamic viscosity of the fluid: how "sticky" it is', n=['s13', 's18'], g=[]),
 at, S('\\rho', 'radius of curvature of the path at that point', n=[x for x in D1N if x not in ('s12', 's13', 's14', 's15', 's16', 's18')], g=['D1-2', 'gend', 'g0']),
 S('\\rho', 'density of the fluid (air, water)', n=['s12', 's13', 's14', 's15', 's16', 's18'], g=['D1-3', 'D1-1']),
 S('k', 'drag constant (drag \\(=kv\\) or \\(kv^2\\)), or the constant in a given \\(a(v)\\) or \\(a(x)\\)', n=D1N, g=['D1-1', 'D1-3', 'g0', 'gend']),
 S('V_T,\\ v_T', 'terminal speed: where the net force becomes zero', 'V_T | v_T'),
 S('\\theta', 'angle (slope, banking angle, or polar angle)'), CD,
 S('\\alpha', 'angular acceleration \\(=\\dot\\omega\\)', n=['s10'], g=[]),
 S('\\alpha', 'slope angle', n=[], g=['D1-3']),
 S('\\beta', 'lean angle of the rider from the vertical'),
 S('\\omega', 'angular velocity \\(=\\dot\\theta\\) (rad/s)', '\\omega | \\dot\\omega', n=D1N, g=None),
 S('\\dot r,\\ \\ddot r', 'rate of change of \\(r\\) and its rate of change (first and second time derivatives)', '\\dot r | \\ddot r'),
 S('r', 'distance from the fixed origin (polar coordinates)', n=D1N, g=[]),
 S('r', 'distance from the axis (in \\(I=\\int r^2\\mathrm dm\\))', n=['s0'], g=['g0', 'D1-3']),
 S('\\vb r,\\ \\vb r\'', 'position vector of the particle (and its new position a moment later)', '\\vb r'),
 S('\\Delta\\vb r', 'displacement: change of position (a vector)'),
 S('\\dot{\\vb r},\\ \\ddot{\\vb r}', 'velocity and acceleration vectors (first and second time derivatives of \\(\\vb r\\))', '\\dot{\\vb r} | \\ddot{\\vb r}'),
 S('\\vb v_{avg}', 'average velocity over \\(\\Delta t\\)', '\\vb v_{avg}'),
 S('\\vb F,\\ \\vb V', 'net force vector and velocity vector', '\\vb F | \\vb V'),
 S('\\vb F\',\\ F\'', 'fictitious (inertial) force \\(=-m\\vb a_{frame}\\), added in an accelerating frame', '\\vb F\' | F\''),
 S('\\vb a_{frame},\\ \\vb a_{bus}', 'acceleration of the moving frame (the bus, the lift)', '\\vb a_{frame} | \\vb a_{bus}'),
 S('\\vb a_B,\\ |\\vb a|', 'acceleration vector (of point \\(B\\)) and its size', '\\vb a_B | \\vb a'),
 S('\\vb u_t,\\ \\vb u_n', 'unit vectors along the path (tangent) and towards the centre of curvature (normal)', '\\vb u_t | \\vb u_n | \\vb u_{t} | \\vb u_{n}'),
 S('\\vb u_r,\\ \\vb u_\\theta', 'unit vectors radially outward and in the direction of increasing \\(\\theta\\)', '\\vb u_r | \\vb u_{\\theta} | \\vb u_\\theta'),
 S('n,\\ t', 'normal (towards the centre of curvature) and tangential (along the velocity) directions', 'n', n=['s9', 's19', 's11'], g=['D1-2', 'g0', 'gend']),
 S('n', 'any power in \\(\\int x^n\\mathrm dx\\)', n=['s3', 's1', 's13'], g=[]),
 S('\\Sigma,\\ \\sum', 'add up all the forces (or moments)', '\\Sigma'),
 S('\\Delta t', 'a short time interval'), S('\\Delta s', 'a short distance along the path'),
 S('\\tau', 'dummy time variable inside the integral', n=['s3'], g=[]),
 S('\\varphi', 'slope angle', n=[], g=['D1-3']),
 S('\\phi', 'lean angle of the rider from the vertical', n=['s11', 's17'], g=[]),
 S('F', 'force (net force in \\(\\Sigma F=ma\\); a named force in an FBD)'),
 S('F_x,\\ F_y,\\ a_x,\\ a_y', 'force and acceleration components along \\(x\\) and \\(y\\)', 'F_x | F_y | a_x | a_y'),
 S('F_n,\\ F_t', 'force components towards the centre of curvature and along the path', 'F_n | F_t'),
 S('F_{net}', 'net (resultant) force', 'F_{net}'),
 S('f', 'friction force', n=['s11', 's18'], g=['D1-2']),
 S('f(v)', 'the given function of speed: \\(\\mathrm dv/\\mathrm dt=f(v)\\)', 'f', n=['s5'], g=[]),
 S('A', 'frontal area facing the flow (for drag)', n=[x for x in D1N if x != 's8' and x != 's2'], g=['D1-3']),
 S('A', 'the car\'s acceleration', n=['s8'], g=[]),
 S('A,\\ A\',\\ P,\\ P\'', 'points on the path at times \\(t\\) and \\(t+\\Delta t\\)', 'A | A\' | P | P\'', n=['s2'], g=[]),
 S('O', 'fixed origin'),
 S('a_0', 'initial acceleration (at the start, when the speed is zero)'),
 S('a_c', 'a constant acceleration'),
 S('b,\\ h', 'given dimensions: wheelbase \\(b\\) and height \\(h\\) of the centre of mass', 'b | h', n=[], g=['D1-3']),
 S('h', 'height of the fall', n=['s3'], g=[]),
 S('C', 'constant of integration (fixed by the starting value)', n=['s13', 's14'], g=[]),
 S('C', 'force in the coupling', n=[], g=['D1-3']),
 S('F_C,\\ m_t', 'coupling force; mass of the trailer', 'F_C | m_t'),
 S('c', 'constant in the given acceleration or drag law (e.g. \\(a=-cv^3\\), drag \\(cV^2\\))', n=['s5', 's14'], g=['D1-1', 'D1-3']),
 S('C_f', 'laminar drag constant: drag \\(=C_fV\\) (for a sphere \\(C_f=3\\pi\\mu d\\))'),
 S('C_d,\\ C_r', 'drag coefficient; rolling-resistance coefficient (rolling resistance \\(=C_rN\\))', 'C_d | C_r'),
 S('c_L,\\ k_L', 'constants of the linear-drag comparison (terminal speed, drag constant)', 'c_L | k_L'),
 S('D', 'drag force', n=['s5'], g=[]),
 S('d', 'diameter of the sphere', n=['s13', 's18'], g=[]),
 S('e', 'Euler\'s number \\(\\approx2.718\\)'),
 S('G', 'centre of mass'),
 S('I,\\ I_w', 'mass moment of inertia (of the wheel)', 'I | I_w'),
 S('m_w,\\ r_w', 'mass and radius of the wheel', 'm_w | r_w'),
 S('N_r,\\ N_f', 'normal reactions at the rear and front wheels', 'N_r | N_f'),
 S('P', 'power', n=[], g=['D1-3']),
 S('p,\\ q', 'the two coefficients in the standard form \\(\\mathrm dy/\\mathrm dt+py=q\\)', 'p | q', n=['s13'], g=[]),
 S('R', 'radius of the circular path (bend)', n=D1N, g=['D1-2', 'gend']),
 S('s_0,\\ v_0,\\ V_0', 'starting position and speed (at \\(t=0\\))', 's_0 | v_0 | V_0 | u', n=D1N, g=['D1-1', 'D1-3']),
 S('s_1,\\ s_2,\\ v_1,\\ v_2,\\ t_1,\\ t_2', 'position, speed and time at instants 1 and 2', 's_1 | s_2 | v_1 | v_2 | t_1 | t_2'),
 S('s_B,\\ t_B', 'distance travelled and time taken to reach point \\(B\\)', 's_B | t_B'),
 S('T', 'tension in the string or rope', n=['s8'], g=['D1-3']),
 S('w', 'shorthand \\(w=v^2\\) used to solve the equation', n=['s12'], g=[]),
 S('x,\\ y', 'coordinates (axes) in the plane; \\(y(x)\\) is the shape of the path', 'x | y', n=D1N, g=['D1-2', 'D1-3', 'g0', 'gend']),
 S('x_0', 'starting position', n=['s5'], g=[]),
 S("x',\\ y'", 'axes moving with the accelerating frame', "x'", n=['s7'], g=[]),
 S("y',\\ y''", 'slope \\(\\mathrm dy/\\mathrm dx\\) and its rate of change \\(\\mathrm d^2y/\\mathrm dx^2\\) of the path', "y'"),
 S('\\ddot y', 'second time derivative of \\(y\\): acceleration', n=['s0', 's4'], g=[]),
 # free vibration (previous syllabus, note p1)
 S('k', 'spring stiffness: force per metre of stretch (N/m)', n=VIB, g=['gold']),
 S('k_1,\\ k_2,\\ k_{eq}', 'stiffnesses of two springs and of the single equivalent spring', 'k_1 | k_2 | k_{eq}'),
 S('F_s', 'spring force \\(=kx\\)'),
 S('x', 'stretch of the spring from its natural length', n=VIB, g=[]),
 S('y', 'displacement of the mass from static equilibrium (down +)', n=VIB, g=['gold']),
 S('\\dot y,\\ \\ddot y', 'velocity and acceleration of the mass', '\\dot y | \\ddot y | \\ddot x', n=VIB, g=['gold']),
 S('y_0,\\ \\dot y_0', 'starting displacement and starting velocity', 'y_0 | \\dot y_0'),
 S('\\hat y', 'amplitude: largest displacement'),
 S('\\delta_{st}', 'static deflection: stretch when the mass hangs at rest \\((k\\delta_{st}=mg)\\)'),
 S('A,\\ B', 'constants in \\(y=A\\cos\\omega_nt+B\\sin\\omega_nt\\), fixed by the starting conditions', 'A | B', n=VIB, g=['gold']),
 S('\\omega_n,\\ f_n,\\ T_n', 'natural frequency (rad/s), natural frequency (Hz), period', '\\omega_n | f_n | T_n'),
 S('f,\\ T', 'frequency (cycles per second) and period (time per cycle)', 'f | T', n=VIB, g=[]),
 S('\\phi', 'phase angle of the oscillation', n=VIB, g=[]),
 S('c', 'damping coefficient: damper force \\(=c\\dot y\\)', n=VIB, g=[]),
 S('\\zeta,\\ \\omega_d', 'damping ratio \\(c/(2\\sqrt{km})\\); damped frequency \\(\\omega_n\\sqrt{1-\\zeta^2}\\)', '\\zeta | \\omega_d'),
 S('r', 'trial exponent in \\(y=e^{rt}\\)', n=VIB, g=[]),
 S('V_g', 'gravitational potential energy'),
 S('h', 'drop height', n=VIB, g=['gold']),
 S('d', 'total stretch of the spring at the lowest point', n=[], g=['gold']),
]
D['D1'] += [
 S('\\theta_{bank},\\ \\beta_{lean}', 'banking angle of the road; lean angle of the rider', '\\theta_{bank} | \\beta_{lean}'),
 S('\\rho_{sphere}', 'density of the sphere\'s material'),
 S('F_{vertical},\\ F_{to\\ centre}', 'force components: vertical, and horizontal towards the centre of the bend', 'F_{vertical} | F_{to centre}'),
 S('i', '\\(\\sqrt{-1}\\) (imaginary unit)'),
 S('P_{wheels},\\ P_{engine}', 'force needed at the wheels; force the engine must supply (given the 45% efficiency)', 'P_{wheels} | P_{engine}'),
 S('v_{terminal}', 'terminal speed'),
]

GEAR = ['p1']
D2N = [f's{i}' for i in range(0, 23)]
D['D2'] = D['D2'] + [
 S('A,\\ B,\\ C,\\ D,\\ O,\\ P', 'labelled points on the body or mechanism (\\(O\\): a fixed pivot or origin)', 'A | B | C | D | O | P', n=D2N, g=['D2-1', 'D2-2', 'D2-3', 'g0', 'gend']),
 S("A',\\ B',\\ C',\\ D'", 'the same points after the body has moved', "A' | B' | C' | D'"),
 S('G', 'centre of mass'),
 S('o,\\ b,\\ c', 'points of the velocity diagram: \\(o\\) = every fixed point (zero velocity); \\(ob\\) = velocity of \\(B\\), \\(bc\\) = velocity of \\(C\\) relative to \\(B\\)', 'o | b | c', n=['s10', 's2', 's7', 's8', 's9'], g=[]),
 S('\\vb r_A,\\ \\vb r_B,\\ \\vb r_P,\\ \\vb r_G', 'position vectors of points \\(A\\), \\(B\\), \\(P\\), and of the centre of mass', '\\vb r_A | \\vb r_B | \\vb r_P | \\vb r_G | \\vb r_C'),
 S('\\vb v_A,\\ \\vb v_B,\\ \\vb v_C,\\ \\vb v_G', 'velocity vectors of points \\(A\\), \\(B\\), \\(C\\), \\(G\\), …', '\\vb v_A | \\vb v_B | \\vb v_C | \\vb v_G | \\vb v_O | \\vb v_F | \\vb v_T | \\vb v_{top} | \\vb v_{bottom}'),
 S('v_A,\\ v_B,\\ v_C,\\ v_G,\\ v_O', 'speeds of points \\(A\\), \\(B\\), \\(C\\), \\(G\\), \\(O\\)', 'v_A | v_B | v_C | v_G | v_O | v_P | v_R | v_b | v_t | v_x | v_{centre} | v_{rack}'),
 S('y_C', 'height of point \\(C\\)'),
 S('\\vb a_G,\\ a_G', 'acceleration of the centre of mass', '\\vb a_G | a_G'),
 S('\\vb a_t,\\ \\vb a_n,\\ a_t,\\ a_n', 'tangential (\\(r\\alpha\\)) and normal, towards the centre (\\(r\\omega^2\\)), acceleration of a point', '\\vb a_t | \\vb a_n | a_t | a_n'),
 S('m_i,\\ \\vb r_i,\\ \\vb v_i,\\ \\vb a_i,\\ r_i', 'mass, position, velocity, acceleration of particle \\(i\\); \\(r_i\\) its distance from the axis', 'm_i | \\vb r_i | \\vb v_i | \\vb a_i | r_i'),
 S('\\vb F_i,\\ \\vb f_i', 'external force on particle \\(i\\); internal force on it from the other particles', '\\vb F_i | \\vb f_i'),
 S('\\vb F,\\ F', 'force (net force in \\(\\sum F=ma\\))', '\\vb F | F | F_{net}'),
 S('F_x,\\ F_y', 'force components along \\(x\\) and \\(y\\)', 'F_x | F_y'),
 S('F_k', 'kinetic friction force \\(\\mu_kN\\)'),
 S('N,\\ N_A', 'normal reaction force (on crate \\(A\\))', 'N | N_A', n=D2N, g=None),
 S('\\mu,\\ \\mu_s,\\ \\mu_k', 'friction coefficient (static: before slipping; kinetic: while sliding)', '\\mu | \\mu_s | \\mu_k | \\mu_{s,}'),
 S('\\vb H,\\ \\vb H_G', 'angular momentum ("moment of momentum") of a particle / of the whole body about \\(G\\)', '\\vb H | \\vb H_G'),
 S('\\vb M_G,\\ M_G,\\ M_O', 'moment (torque) about \\(G\\) / about \\(O\\)', '\\vb M_G | M_G | M_O'),
 S('M', 'moment (torque) applied to the body', n=D2N, g=None),
 S('\\vb T,\\ \\tau,\\ \\tau_{net}', 'torque \\(=\\vb r\\times\\vb F\\) (net torque)', '\\vb T | \\tau | \\tau_{net}'),
 S('\\vb d,\\ d', 'distance (offset) from the centre-of-mass axis to the parallel axis', '\\vb d | d'),
 S('\\vb u,\\ \\vb v,\\ u_1,\\dots,v_3', 'two general vectors and their components (cross-product rule)', '\\vb u | u_1 | u_2 | u_3 | v_1 | v_2 | v_3', n=['s7'], g=[]),
 S('\\vb u_x,\\ \\vb u_y,\\ \\vb u_z,\\ \\hat\\imath,\\ \\hat\\jmath,\\ \\hat k', 'unit vectors along \\(x\\), \\(y\\), \\(z\\)', '\\vb u_{x} | \\vb u_{y} | \\vb u_{z} | \\vb u_x | \\vb u_y | \\vb u_z'),
 S('x,\\ y,\\ z', 'coordinates; \\(z\\) points out of the page', 'x | y | z'),
 S('r_x,\\ r_y', 'components of the position vector \\(\\vb r\\)', 'r_x | r_y'),
 S('\\dot x', 'velocity of the piston (slider) along its guide'),
 S('\\theta,\\ \\theta_0', 'angle turned (crank angle); \\(\\theta_0\\) its starting value', '\\theta | \\theta_0'),
 S('\\theta_2,\\ \\theta_3', 'angles of links 2 and 3 of a four-bar linkage', '\\theta_2 | \\theta_3'),
 S('l,\\ L', 'length of the connecting rod / of the bar', 'l | L'),
 S('R,\\ R_1', 'radius (outer); inner radius of an annulus', 'R | R_1'),
 S("R',\\ I'", 'new radius and new moment of inertia after the change', "R'"),
 S('r_1,\\ r_2', 'radii (inner and outer, or of two gears/pulleys)', 'r_1 | r_2'),
 S('m_1,\\ m_2', 'small pieces of mass at distances \\(r_1,r_2,\\dots\\)', 'm_1 | m_2'),
 S('I_{cm},\\ I_{centre},\\ I_{end}', 'moment of inertia about the centre of mass / centre / one end', 'I_{cm} | I_{centre} | I_{end}'),
 S('I_{disk},\\ I_{ring}', 'moment of inertia of a disk / of a ring', 'I_{disk} | I_{ring}'),
 S('I_w,\\ m_w,\\ r_w', 'moment of inertia, mass and radius of the wheel', 'I_w | m_w | r_w'),
 S('\\rho,\\ \\rho_L,\\ \\rho_A,\\ \\rho_a,\\ \\sigma', 'density: per volume, per length, per area', '\\rho | \\rho_L | \\rho_A | \\rho_a | \\sigma'),
 S('V', 'volume'),
 S('s', 'radius of the thin ring slice (integration variable)', n=['s15', 's19', 's22'], g=['D2-2']),
 S('s', 'distance travelled', n=['s4'], g=[]),
 S('u', 'starting velocity', n=['s4'], g=[]),
 S('t', 'time'), S('t_1,\\ t_2', 'start and end times', 't_1 | t_2'),
 S('KE,\\ E_k,\\ T', 'kinetic energy (\\(\\tfrac12mv^2\\) or \\(\\tfrac12I\\omega^2\\))', 'K | E | E_k', n=D2N, g=None),
 S('T', 'kinetic energy', n=[], g=['D2-2', 'gend']),
 S('T,\\ T_1,\\ T_2,\\ T_A,\\ T_B', 'tensions in the rope or belt (on each side)', 'T | T_1 | T_2 | T_A | T_B', n=['s17', 's9', 's20'], g=['D2-3']),
 S('\\Delta E,\\ \\Delta E_k', 'change in (kinetic) energy', '\\Delta E | \\Delta E_k'),
 S('\\Delta', '"change in": value after − value before'),
 S('\\Sigma,\\ \\sum', 'add up all the forces (or moments)', '\\Sigma'),
 S('a_L', 'acceleration of the lift'),
 S('k', 'radius of gyration: \\(I=mk^2\\)', n=['s17'], g=['D2-2']),
 S('h', 'height', n=D2N, g=['D2-1']),
 S('n', 'normal direction (towards the centre)', n=D2N, g=[]),
 S('e', 'Euler\'s number \\(\\approx2.718\\)', n=['s6'], g=[]),
 S('p', 'linear momentum \\(=mv\\)', n=['s14', 's6'], g=[]),
 S('g', 'gravitational acceleration \\(9.81\\ \\mathrm{m/s^2}\\)'),
 S('J', 'joule (unit of energy)'),
 # gears (previous syllabus, note p1)
 S('P,\\ Q', 'pitch point: where the two pitch circles touch on the line of centres', 'P | Q', n=GEAR, g=['gold']),
 S('O_1,\\ O_2', 'centres of gear 1 and gear 2', 'O_1 | O_2 | \\vb r_{O_1} | \\vb r_{O_2}'),
 S('C', 'contact point of the teeth', n=GEAR, g=[]),
 S('\\vb r_C,\\ \\vb v_{C1},\\ \\vb v_{C2}', 'position of the contact point; its velocity as a point of gear 1 / of gear 2', '\\vb r_C | \\vb v_{C1} | \\vb v_{C2}'),
 S('\\vb v_{T1},\\ \\vb v_{T2},\\ v_{slide}', 'velocities of the tangent points; sliding speed between the teeth', '\\vb v_{T1} | \\vb v_{T2} | v_{T1} | v_{T2} | v_{slide}'),
 S('\\phi,\\ \\phi_1,\\ \\phi_2,\\ \\phi_C', 'pressure angle (angle of the line of action) and contact angles', '\\phi | \\phi_1 | \\phi_2 | \\phi_C'),
 S('r_b,\\ r_{b1},\\ r_{b2}', 'base-circle radius (of gear 1, gear 2)', 'r_b | r_{b1} | r_{b2}'),
 S('N,\\ N_1,\\ N_2,\\ N_A,\\dots', 'number of teeth (on gear 1, 2, A, B, …)', 'N | N_1 | N_2 | N_A | N_B | N_C | N_D | N_S | N_{P1} | N_{P2} | N_{driver} | N_{driven}', n=GEAR, g=['gold']),
 S('n,\\ n_{planets}', 'number of external meshes; number of planets', 'n | n_{planets}', n=GEAR, g=[]),
 S('e', 'train value: output speed ÷ input speed', n=GEAR, g=[]),
 S('S,\\ S_1,\\ S_2', 'sun gear(s)', 'S | S_1 | S_2'),
 S('P,\\ P_1,\\ P_2', 'planet gears', 'P_1 | P_2'),
 S('A', 'annulus (ring gear)', n=GEAR, g=['gold']),
 S('r_A,\\ r_S,\\ r_P,\\ r_{P1},\\ r_{P2}', 'pitch radii of the annulus, sun and planets', 'r_A | r_S | r_P | r_{P1} | r_{P2}'),
 S('T,\\ T_1,\\ T_2', 'tangent points of the line of action on the base circles', 'T | T_1 | T_2', n=GEAR, g=[]),
 S('R', 'tangent point on base circle 1', n=GEAR, g=['gold']),
 S('o', 'pole of the velocity diagram (zero velocity)', n=GEAR, g=[]),
 S('s', 'distance along the line of action', n=GEAR, g=[]),
 S('p', 'circular pitch: distance between neighbouring teeth along the pitch circle', n=GEAR, g=[]),
 S('F', 'force between the teeth', n=GEAR, g=[]),
]
D['D2'] += [S('B', 'gear B (meshes with gear A)', n=[], g=['gold'])]

VB, GR, OR, RN = ['D1-5'], ['D2-4'], ['D3-6'], ['D3-7']
D['PREV'] += [
 # vibration
 S('y,\\ \\dot y,\\ \\ddot y', 'displacement of the mass from static equilibrium, its velocity and acceleration', 'y | \\dot y | \\ddot y', g=VB + ['gend']),
 S('y_0,\\ \\dot y_0,\\ v_0', 'starting displacement and starting velocity', 'y_0 | \\dot y_0 | v_0', g=VB + ['gend']),
 S('\\hat y,\\ Y', 'amplitude: largest displacement', '\\hat y | Y'),
 S('\\ddot y_{max},\\ v_{max},\\ a_{max}', 'largest acceleration / speed during the vibration', '\\ddot y_{max} | v | a | a_{max}', g=VB),
 S('\\delta_{st}', 'static deflection: stretch when the mass hangs at rest \\((k\\delta_{st}=mg)\\)'),
 S('k', 'spring stiffness (N/m)'), S('m', 'mass'),
 S('A,\\ B,\\ C_1,\\ C_2', 'constants in \\(y=A\\cos\\omega_nt+B\\sin\\omega_nt\\), fixed by the starting conditions', 'A | B | C_1 | C_2', g=VB + ['gend']),
 S('\\phi', 'phase angle'),
 S('f,\\ f_n,\\ T,\\ T_n', 'frequency (Hz) and period (s) of the vibration', 'f | f_n | T | T_n', g=VB + ['gend']),
 S('h,\\ d', 'drop height; extra stretch of the spring at the deepest point', 'h | d', g=VB + ['gend']),
 # gears
 S('\\omega_1,\\ \\omega_2', 'angular velocities of gear 1 and gear 2'),
 S('r,\\ r_1,\\ r_2', 'radii (base or pitch circles) of gears 1 and 2', 'r | r_1 | r_2', g=GR + ['gend']),
 S('N_1,\\ N_2,\\ N_a,\\ N_s,\\ N_p', 'numbers of teeth (gear 1, 2; annulus, sun, planet)', 'N_1 | N_2 | N_a | N_s | N_p | N_{P1} | N_{P2} | N_{S1} | N_{S2}'),
 S('A,\\ C,\\ Q', 'annulus (ring gear); carrier (arm); pitch point', 'A | C | Q', g=GR),
 S('e', 'train value: output speed ÷ input speed', g=GR + ['gend']),
 S('x', 'number of turns given to a gear in the tabular method', g=GR),
 S('O_1,\\ O_2', 'centres of gears 1 and 2', 'O_1 | O_2'),
 S('o,\\ a,\\ b,\\ p,\\ r,\\ y', 'points of the velocity diagram (\\(o\\): zero velocity)', 'o | a | b | p | r | y', g=GR),
 S('v_A,\\ v_P,\\ v_R,\\ v_{slide}', 'velocities of points \\(A\\), \\(P\\), \\(R\\); sliding speed of the teeth', 'v_A | v_P | v_R | v_{slide}', g=GR),
 # orbits
 S('r,\\ r_0', 'distance from the Earth\'s centre; at burnout', 'r | r_0', g=OR + ['D3-7', 'gend']),
 S('r_A,\\ r_P', 'radius at point \\(A\\), at point \\(P\\)', 'r_A | r_P'),
 S('V,\\ v', 'speed of the satellite', 'V | v', g=OR + ['gend']),
 S('V_A,\\ V_B,\\ V_C,\\ V_P', 'satellite speed at points \\(A\\), \\(B\\), \\(C\\), \\(P\\)', 'V_A | V_B | V_C | V_P | v_A'),
 S('V_c,\\ v_c', 'circular-orbit speed \\(\\sqrt{gR_E^2/r}\\)', 'V_c | v_c'),
 S('V_{esc},\\ V_{par}', 'escape (parabolic) speed \\(=\\sqrt2\\,V_c\\)', 'V_{esc} | V_{par}'),
 S('v_r,\\ v_\\theta', 'velocity components along the radius and perpendicular to it', 'v_r | v_\\theta | V_r | v_{theta}'),
 S('\\theta', 'angle around the orbit from perigee, at Earth\'s centre'),
 S('h', 'angular momentum per unit mass \\(=r_pV_p\\)', g=OR),
 S('h_{circ},\\ h_{par}', 'altitudes for the circular and the parabolic case', 'h_{circ} | h_{par}'),
 S('a', 'semi-major axis of the ellipse', g=OR),
 S('A,\\ B,\\ C,\\ O,\\ P', 'labelled points on the orbit figure (\\(O\\): Earth\'s centre)', 'A | B | C | O | P', g=OR),
 S('T', 'period of the orbit', g=OR),
 S('G', 'universal gravitational constant'),
 # re-entry
 S('\\rho,\\ \\rho_0', 'air density at height \\(y\\); at sea level', '\\rho | \\rho_0 | \\rho_o'),
 S('y', 'height above sea level', g=RN + ['gend']),
 S('D', 'drag force'),
 S('A', 'frontal area', g=RN + ['gend']),
 S('B', 'ballistic parameter \\(C_D\\rho_0AH/(m\\cos\\psi)\\)', g=RN + ['gend']),
 S('|a|,\\ |a|_{max},\\ |a|_{entry}', 'deceleration; its peak; its value at entry', 'a | a_{max} | a_{entry} | a_{40}', g=RN + ['gend']),
 S('n', 'deceleration limit as a multiple of \\(g\\)'),
 S('v,\\ v_i', 'speed along the path; entry speed', 'v | v_i', g=RN),
 S('y_{a,max}', 'height of peak deceleration'),
 S('M_0,\\ M_1', 'rocket mass before and after the retro-burn', 'M_0 | M_1'),
 S('e', 'Euler\'s number \\(\\approx2.718\\)', g=RN),
]
D['PREV'] += [S('s', 'distance travelled along the entry path', g=RN), S('v_0', 'speed at burnout (orbit) / at entry (re-entry)', g=OR + RN), S('v^*', 'speed at the moment of peak deceleration', 'v', g=RN)]

DET_N, DET_G = ['s19', 's20', 's21', 's24', 's22', 's23'], ['S1-2', 'g0', 'gend']
D['S1'] = [e for e in D['S1'] if e is not x_] + [
 S('x', 'position coordinate (distance along \\(x\\))', n=[f's{i}' for i in range(26) if f's{i}' not in DET_N[:2] + ['s24']], g=['S1-1', 'S1-3', 'S1-4', 'S1-5']),
 S('x', 'degree of static indeterminacy \\(x=r+v-3n\\) (0 determinate, >0 indeterminate, <0 movable)', n=DET_N, g=DET_G),
 S('r,\\ r_A,\\ r_C', 'number of support reactions (at \\(A\\), at \\(C\\))', 'r | r_A | r_C', n=DET_N, g=DET_G),
 S('v', 'number of internal forces passed by the connections (hinges, struts) between bodies', n=DET_N + ['s11', 's18'], g=DET_G),
 S('n', 'number of rigid bodies', n=DET_N + ['s18'], g=DET_G),
 S('\\vb r', 'position vector from the moment point to a point on the force\'s line', '\\vb r', n=None),
 S('x,\\ y,\\ z', 'coordinate axes (right, up, out of the page)', 'y | z'),
 S('\\vb u_x,\\ \\vb u_y,\\ \\vb u_z', 'unit vectors along \\(x\\), \\(y\\), \\(z\\)', '\\vb u_{x} | \\vb u_{y} | \\vb u_{z}'),
 S('\\vb F,\\ \\vb F_1,\\ \\vb F_2,\\dots,\\vb F_i,\\vb F_n', 'force vectors (force number 1, 2, …, \\(i\\), …, \\(n\\))', '\\vb F | \\vb F_1 | \\vb F_2 | \\vb F_3 | \\vb F_i | \\vb F_n'),
 S('F_x,\\ F_y,\\ F_z', 'components of a force along \\(x\\), \\(y\\), \\(z\\)', 'F_x | F_y | F_z'),
 S('F_{ix},\\ F_{iy},\\ F_{iz}', 'components of force number \\(i\\)', 'F_{ix} | F_{iy} | F_{iz} | F_{iH}'),
 S('\\alpha,\\ \\beta,\\ \\gamma', 'angles a force makes with the \\(x\\), \\(y\\), \\(z\\) axes', '\\alpha | \\beta | \\gamma'),
 S('\\alpha_R,\\ \\beta_R,\\ \\gamma_R', 'angles the resultant makes with the axes', '\\alpha_R | \\beta_R | \\gamma_R'),
 S('\\vb R,\\ R_x,\\ R_y,\\ R_z', 'resultant force and its components', '\\vb R | R_x | R_y | R_z'),
 S('R_1,\\ R_2,\\ R_3', 'support reactions (rollers 1, 2, 3)', 'R_1 | R_2 | R_3'),
 S('\\vb M_i,\\ M_i', 'moment of couple (or force) number \\(i\\)', '\\vb M_i | M_i | M_{ix} | M_{iy} | M_{iz}'),
 S('\\vb M_R,\\ M_R', 'resultant moment', '\\vb M_R | M_R | M_{Rx} | M_{Ry} | M_{Rz}'),
 S('M_x,\\ M_y,\\ M_z', 'components of a moment about the \\(x\\), \\(y\\), \\(z\\) axes', 'M_x | M_y | M_z'),
 S('M_0,\\ M_w', 'applied couple; couple from the wall (fixed end)', 'M_0 | M_w'),
 S('h', 'perpendicular distance between the lines of the two forces of a couple (lever arm)', n=['s9', 's10', 's11', 's21', 's22'], g=[]),
 S('h,\\ b', 'height and base (width) of a shape', 'h | b', n=['s16', 's7', 's8'], g=['S1-5']),
 S('d', 'distance of the moment point from a force\'s line'),
 S('A,\\ B,\\ C,\\ D,\\ O', 'labelled points (supports, joints, origin)', 'A | B | C | D | O'),
 S('A_1,\\ A_2,\\ a,\\ b', 'points on a force\'s line of action; tail and head of the force chain', 'A_1 | a', n=['s2', 's7'], g=[]),
 S('A_H,\\ A_V,\\ B_H,\\ B_V,\\ C_V,\\ B_x,\\ C_y', 'support reactions: horizontal (H, x) and vertical (V, y) parts at \\(A\\), \\(B\\), \\(C\\)', 'B_H | B_V | C_V | B_x | C_y'),
 S('H,\\ R', 'horizontal and vertical reaction at the wall', 'H', n=['s13'], g=['S1-3']),
 S('A,\\ A_i,\\ A_h', 'area; area of part \\(i\\); area of a hole', 'A_i | A_h', n=None),
 S('x_i,\\ y_i,\\ x_h', 'centroid coordinates of part \\(i\\) (and of the hole)', 'x_i | y_i | x_h'),
 S('G,\\ G_i,\\ G_1,\\dots,G_n', 'weight (of part \\(i\\))', 'G | G_i | G_1 | G_n | \\vb G', n=[f's{i}' for i in range(26) if f's{i}' not in ('s18', 's20')], g=[]),
 S('C_i', 'centre of gravity of part \\(i\\)'),
 S('G,\\ G_H,\\ G_V', 'hinge, and the two forces it passes (horizontal, vertical)', 'G | G_H | G_V', n=['s18', 's20'], g=[]),
 S('S,\\ P', 'strut; rectangular hinge (parallel motion)', 'S | P', n=['s18', 's19', 's20'], g=[]),
 S('N', 'normal (axial) force across a cut'),
 S('V,\\ m', 'volume; mass', 'V | m', n=['s15', 's3', 's6'], g=[]),
 S('\\varrho', 'density (mass per volume)'), S('g', 'gravitational acceleration'),
 S('f,\\ \\vb e', 'weight per unit volume \\(\\varrho g\\); unit vector pointing down', 'f | \\vb e', n=['s15'], g=[]),
 S('f', 'line of action of the force', n=['s2', 's18'], g=[]),
 S('p', 'pressure (force per area)'),
 S('s,\\ t', 'arc length along a wire; plate thickness', 's | t'),
]
D['S1'] += [S('r', 'size of \\(\\vb r\\): distance from the moment point', n=['s10'], g=[]),
            S('r', 'number of support reactions', n=['s18', 's25'], g=[]),
            S('n', 'number of forces', n=['s7'], g=[])]

D['S2'] += [
 S('A,\\ B,\\ C,\\ D,\\ E', 'labelled points on the beam (supports, load points, cut points)', 'A | B | C | D | E', n=None, g=None),
 S('a,\\ b,\\ c,\\ e', 'distances along the beam to a load, couple or region boundary (\\(e\\): bracket offset)', 'a | b | c | e'),
 S('a_i,\\ b_j', 'distance from \\(A\\) to force number \\(i\\) / to couple number \\(j\\)', 'a_i | b_j'),
 S('F_i,\\ F_1,\\dots,F_n', 'point forces on the beam (number \\(i\\))', 'F_i | F_1 | F_2 | F_n'),
 S('M_j,\\ M_0,\\ M_1,\\ m,\\ C', 'applied couples on the beam', 'M_j | M_0 | M_1 | m | C', n=[f's{i}' for i in range(20) if f's{i}' not in ('s1',)], g=None),
 S('C', 'the cut point (where the resultant of the cut-face forces is placed)', n=['s1'], g=[]),
 S('F_H,\\ F_V', 'horizontal and vertical parts of an inclined force', 'F_H | F_V'),
 S('B_H,\\ B_V,\\ C_y', 'horizontal and vertical reaction at \\(B\\); vertical reaction at \\(C\\)', 'B_H | B_V | C_y'),
 S('R_A,\\ R_B,\\ R_1,\\ R_2', 'support reactions (at \\(A\\), \\(B\\); at supports 1, 2)', 'R_A | R_B | R_1 | R_2'),
 S('F_x,\\ F_y', 'force components along \\(x\\) and \\(y\\)', 'F_x | F_y'),
 S('M_B,\\ M_C,\\ M_D,\\ M_E', 'bending moment at point \\(B\\), \\(C\\), … (or moment about it in \\(\\sum M_B\\))', 'M_B | M_C | M_D | M_E'),
 S('V_B,\\ V_D', 'shear force at \\(B\\), at \\(D\\)', 'V_B | V_D'),
 S('V_{I},\\ M_{I},\\ V_{II},\\dots', 'shear force and bending moment in region I, II, III of the beam', 'V_{I} | V_{II} | V_{III} | M_{I} | M_{II} | M_{III}'),
 S('F_r,\\ \\bar x,\\ \\bar y', 'resultant of a distributed load, and where it acts', 'F_r | \\bar y'),
 S('x_0', 'start of the load'), S('h', 'peak height of the load triangle'),
 S('\\alpha', 'angle of the inclined force to the beam'),
 S('N', 'normal (axial) force across the cut (+ tension)'),
 S('k', 'number of couples / slope of a ramp load (kN/m per m)'),
 S('n', 'number of point forces / power in the bracket \\([x-a]^n\\)'),
 S('P', 'point load'),
 S('F', 'shear force (in this example only)', n=['s4'], g=[]),
 S('p', 'small forces spread over the cut face'), S('R', 'resultant force on the cut face'),
 S('G', 'hinge (pin) joint'), S('d', 'bracket offset (lever arm of the force)'),
 S('z', 'downward axis used in the integral method'),
]

S3N = [f's{i}' for i in range(25)]
D['S3'] = [e for e in D['S3'] if e is not x_] + [
 S('x,\\ y,\\ z', 'axes of the element (or along the bar: \\(x\\) = distance along it)', 'x | y | z'),
 S("x',\\ y'", 'axes turned by \\(\\theta\\) from \\(x\\), \\(y\\)', "x' | y'"),
 S('x_p,\\ y_p', 'principal axes (turned by \\(\\theta_p\\))', 'x_p | y_p'),
 S("\\sigma_{x'},\\ \\tau_{x'y'}", 'normal and shear stress on the turned face', "\\sigma_{x'} | \\sigma_{y'} | \\tau_{x'y'}"),
 S('\\sigma_z,\\ \\tau_{xz},\\ \\tau_{yz}', 'stresses involving the third axis \\(z\\) (zero in plane stress)', '\\sigma_z | \\tau_{xz} | \\tau_{yz} | \\varepsilon_z'),
 S('\\tau_{yx}', 'shear stress on the \\(y\\) face (\\(=\\tau_{xy}\\))'),
 S('\\sigma,\\ \\tau', 'normal stress (+ tension) and shear stress', '\\sigma | \\tau'),
 S('\\sigma_{max},\\ \\sigma_{min}', 'largest and smallest normal stress (principal stresses)', '\\sigma_{max/min} | \\sigma_{max} | \\sigma_{min}'),
 S('\\sigma_M', 'mean stress: centre of Mohr\'s circle \\(=(\\sigma_x+\\sigma_y)/2\\)'),
 S('r', 'radius of Mohr\'s circle \\(=\\tau_{max}\\)', n=['s17', 's18', 's19', 's16', 's21', 's23', 's24'], g=None),
 S('M', 'centre of Mohr\'s circle'),
 S("P,\\ P'", 'points on Mohr\'s circle for the \\(x\\) face \\((\\sigma_x,\\tau_{xy})\\) and the \\(y\\) face \\((\\sigma_y,-\\tau_{xy})\\)', "P | P'"),
 S("Q,\\ Q',\\ a,\\ b", 'points on Mohr\'s circle for the turned faces, and their coordinates', "Q | Q' | a | b"),
 S("S,\\ S'", 'points on Mohr\'s circle for the principal stresses', "S | S'"),
 S('\\sigma_Q,\\ \\tau_Q', 'stresses read at point \\(Q\\)', '\\sigma_Q | \\tau_Q'),
 S('\\phi', 'angle of point \\(P\\) measured on Mohr\'s circle', n=['s17'], g=[]),
 S('O,\\ Q,\\ R', 'corners of the wedge cut from the element', 'O | R', n=['s14'], g=[]),
 S('t', 'thickness of the element (wedge)', n=['s14'], g=[]),
 S('\\sigma_{\\parallel},\\ \\sigma_{\\perp}', 'normal stress parallel and perpendicular to the grain', '\\sigma_{parallel} | \\sigma_{perp}'),
 S('\\sigma_0', 'stress from the axial load \\(F/A\\)'),
 S('\\varphi', 'angle of the inclined cut to the cross-section'),
 S('F', 'axial force on the bar'),
 S('l,\\ \\Delta l', 'length of the bar; its change in length', 'l | \\Delta l'),
 S('\\Delta l_C,\\ \\Delta l_S', 'shortening of the copper tube / steel cylinder', '\\Delta l_C | \\Delta l_S'),
 S('F_C,\\ F_S,\\ \\sigma_C,\\ \\sigma_S', 'force and stress carried by the copper tube / steel cylinder', 'F_C | F_S | \\sigma_C | \\sigma_S'),
 S('A_C,\\ A_S,\\ E_C,\\ E_S', 'area and Young\'s modulus of copper / steel', 'A_C | A_S | E_C | E_S'),
 S('F_i,\\ A_i,\\ E_i', 'force, area, modulus of part \\(i\\) (sharing a load)', 'F_i | A_i | E_i | A_j | E_j'),
 S('A_{req}', 'smallest area that keeps the stress allowable'),
 S('\\sigma_{allow}', 'allowable stress: the most the material may safely carry', '\\sigma_{allow}'),
 S('A_a,\\ \\sigma_t', 'actual (shrinking) area; true stress \\(F/A_a\\)', 'A_a | \\sigma_t'),
 S('\\sigma_P,\\ \\sigma_Y', 'proportional limit; yield stress', '\\sigma_P | \\sigma_Y'),
 S('\\varepsilon_{pl}', 'permanent (plastic) strain'),
 S('\\alpha_T,\\ \\Delta T', 'thermal expansion coefficient (per °C); temperature change', '\\alpha_T | \\Delta T'),
 S('\\varepsilon_T', 'thermal strain \\(\\alpha_T\\Delta T\\)'),
 S('\\mu\\varepsilon', 'microstrain (\\(10^{-6}\\))', '\\mu'),
 S('u(x)', 'displacement of the cross-section at \\(x\\)', 'u'),
 S('r_0', 'radius at the narrow end of the tapered bar'),
 S('k', 'bulk modulus: resistance to uniform compression'),
 S('p', 'uniform (hydrostatic) pressure'),
 S('e', 'volumetric strain: fractional change of volume'),
 S('V,\\ V_0,\\ \\Delta V', 'volume (original), change of volume', 'V | V_0 | \\Delta V', n=['s12'], g=[]),
 S('V', 'shear force across a cut', n=['s0'], g=[]),
 S('\\Delta t,\\ \\Delta_{AB},\\ \\Delta_{CD}', 'change in thickness; change in length of lines \\(AB\\), \\(CD\\)', '\\Delta t | \\Delta_{AB} | \\Delta_{CD}'),
 S('c', 'the cut line'),
]
D['S3'] += [S('r', 'radius of the bar', n=['s1'], g=[])]

D['S4'] += [
 S('x,\\ y,\\ z', 'axes: \\(x\\) along the beam, \\(y\\) sideways, \\(z\\) down (from the centroid)', 'x | y'),
 S('\\sigma,\\ \\varepsilon', 'normal (bending) stress and strain in a fibre', '\\sigma | \\varepsilon'),
 S('\\sigma_{max},\\ \\sigma_{top},\\ \\sigma_{bottom}', 'largest bending stress; stress at the top and bottom fibres', '\\sigma_{max} | \\sigma_{top} | \\sigma_{bottom}'),
 S('\\sigma_x,\\ \\sigma_y,\\ \\tau_{xy}', 'stresses of S3 (same transformation rules as \\(I_y,I_z,I_{yz}\\))', '\\sigma_x | \\sigma_y | \\tau_{xy}'),
 S('c', 'constant in \\(\\sigma=cz\\) (stress grows linearly with \\(z\\)); \\(c=M/I_y\\)'),
 S('\\rho,\\ \\theta', 'radius of curvature of the bent beam; angle between two neighbouring sections', '\\rho | \\theta'),
 E_, S('F', 'applied force (or force on a small patch, \\(\\mathrm dF=\\sigma\\,\\mathrm dA\\))'),
 S('N,\\ V', 'normal force and shear force across the cut', 'N | V'),
 S('q', 'distributed load'), S('a,\\ L', 'distance of a load from its support; beam length', 'a | L'),
 S('C', 'centroid of the cross-section'),
 S('S_y,\\ S_z,\\ Q_y', 'first moments of area \\(\\int z\\,\\mathrm dA\\), \\(\\int y\\,\\mathrm dA\\)', 'S_y | S_z | Q_y'),
 S('I_y,\\ I_z,\\ I_{yz},\\ I_{xy}', 'second moments of area about \\(y\\), \\(z\\); product of inertia', 'I_{xy}'),
 S('I_C,\\ \\bar I,\\ I_{\\bar y}', 'second moment about an axis through the centroid', 'I_C | \\bar I | I_{bar y} | I_{bar xbar y} | I_{xy,C}'),
 S('I_1,\\ I_2,\\ \\bar I_1,\\ \\bar I_2,\\ I_i', 'second moments of the pieces (about the common axis / their own centroids)', 'I_1 | I_2 | \\bar I_1 | \\bar I_2 | I_i'),
 S('I_{top}', 'second moment about the top edge'),
 S('J,\\ I_p', 'polar moment of area (for twisting)', 'J'),
 S('A_1,\\ A_2,\\ A_i', 'areas of the pieces', 'A_1 | A_2 | A_i'),
 S('d,\\ d_1,\\ d_2', 'distance between a piece\'s centroid and the axis (parallel-axis theorem)', 'd | d_1 | d_2', n=[f's{i}' for i in range(20) if f's{i}' != 's13'], g=None),
 S('D', 'diameter'), S('d', 'web depth / diameter', n=['s13'], g=[]),
 S('\\bar x,\\ \\bar y,\\ \\bar x_i,\\ \\bar y_i', 'centroid coordinates (of piece \\(i\\))', '\\bar x | \\bar y | \\bar x_1 | \\bar x_2 | \\bar x_i | \\bar y_1 | \\bar y_2 | \\bar y_i | \\bar z_{bottom} | x_i | y_i'),
 S('z_1,\\ z_2,\\ z_{max}', 'depth of piece centroids; distance to the extreme fibre', 'z_1 | z_2 | z_{max}'),
 S('W', 'section modulus \\(I/z_{max}\\)'),
 S('k,\\ r_g,\\ r_{gy},\\ r_{gz},\\ r_{gp}', 'radius of gyration: \\(I=Ak^2\\)', 'k | r_g | r_{gy} | r_{gz} | r_{gp}'),
 S('m', 'mass'), S('R', 'radius of the circle'),
 S('b,\\ t,\\ w', 'flange width, thickness, section width', 'b | t | w'),
]

D['S5'] += [
 E_, S('A,\\ B,\\ C', 'labelled points (supports) on the beam; also the reaction forces there', 'A | B | C'),
 S('A_V,\\ M_A', 'vertical reaction and reaction moment at the wall \\(A\\)', 'A_V | M_A'),
 S('F_y', 'vertical force components'),
 S('a,\\ b', 'distances of the load from the left and right supports \\((a+b=l)\\)', 'a | b', n=[f's{i}' for i in range(17) if f's{i}' != 's5'], g=None),
 S('b,\\ h', 'breadth and height of the rectangular section', 'b | h', n=['s5'], g=['S5-1']),
 S('n', 'power in the Macaulay bracket \\([x-a]^n\\)'),
 S('M_0', 'applied couple'),
 S('M_{max}', 'largest bending moment'),
 S('N,\\ V', 'normal force and shear force across the cut', 'N | V'),
 S('V_1,\\ V_2,\\ M_1,\\ M_2,\\ w_1,\\ w_2', 'shear, moment and deflection from load case 1 and load case 2 (superposition)', 'V_1 | V_2 | M_1 | M_2 | w_1 | w_2'),
 S('q_1,\\ F_2', 'the two load cases: line load, point force', 'q_1 | F_2'),
 S('w_{I},\\ w_{II}', 'deflection in region I and region II', 'w_{I} | w_{II}'),
 S('w_{max},\\ w_{mid},\\ w_{tip},\\ w_A,\\ w_B', 'deflection: largest, at mid-span, at the tip, at \\(A\\), at \\(B\\)', 'w_{max} | w_{mid} | w_{tip} | w_A | w_B | w_{beam}'),
 S('w_0', 'intensity of the uniform load (per metre)'),
 S('\\theta_{tip}', 'slope at the tip'),
 S('x_m', 'position of the largest deflection'),
 S('s', 'distance measured from the wall'),
 S('\\delta,\\ \\delta_B', 'deflection of the spring support (at \\(B\\)) \\(=R/k\\)', '\\delta | \\delta_B'),
 S('R', 'force in the removed (redundant) support'),
 S('k', 'spring stiffness: force ÷ deflection'),
 S('\\psi,\\ \\psi\'', 'tilt angle of a cross-section, and its rate of change along \\(x\\)', '\\psi'),
 S('\\rho', 'radius of curvature of the bent axis'),
 S('u', 'displacement along \\(x\\) of a point in the beam'),
 S('\\sigma,\\ \\tau', 'normal stress and shear stress', '\\sigma | \\tau'),
 S('\\varepsilon,\\ \\varepsilon_z,\\ \\gamma', 'normal strain (along \\(x\\), \\(z\\)) and shear strain', '\\varepsilon | \\varepsilon_z | \\gamma'),
 S('G', 'shear modulus'),
 S("P,\\ P'", 'a point in the section before and after bending', "P | P'"),
 S('t', 'thickness'), S('m', 'metre (in the unit check)'),
]
D['S5'] += [S('p', 'a point force at \\(x=a\\) (shorthand inside the cases)', n=['s8'], g=[])]
D['S6'] += [
 S('A,\\ B,\\ C,\\ D,\\ E', 'labelled points (walls, gears, load points) along the shaft', 'A | B | C | D | E'),
 S('x,\\ y,\\ z', 'axes: \\(x\\) along the shaft; \\(y\\), \\(z\\) across the section', 'x | y | z'),
 S('\\rho', 'distance from the shaft axis to the point'),
 S('c,\\ c_i', 'outer radius of the shaft (of segment \\(i\\))', 'c | c_i'),
 S('\\gamma,\\ \\gamma_{max}', 'shear strain (largest at the surface)', '\\gamma | \\gamma_{max}'),
 S('\\nu,\\ E', 'Poisson\'s ratio; Young\'s modulus', '\\nu | E'),
 S('\\sigma_1,\\ \\sigma_2', 'principal stresses (\\(=\\pm\\tau\\) on \\(45^\\circ\\) planes)', '\\sigma_1 | \\sigma_2 | \\sigma_{1,2}'),
 S('\\omega,\\ f,\\ n', 'shaft speed in rad/s, in rev/s, in rev/min', '\\omega | f | n'),
 S('\\omega_B,\\ \\omega_C,\\ \\varphi_B,\\ \\varphi_C', 'speed and rotation of gear \\(B\\) / gear \\(C\\)', '\\omega_B | \\omega_C'),
 S('P', 'power transmitted \\(=T\\omega\\)'),
 S('M,\\ M_x,\\ M_A', 'torque (moment about the shaft axis); wall torque at \\(A\\)', 'M | M_x | M_A'),
 S('T_A,\\ T_B,\\ T_C,\\ T_E', 'torque at \\(A\\), \\(B\\), \\(C\\), \\(E\\) (wall or gear torque)', 'T_A | T_B | T_C | T_E'),
 S("T'", 'torque passed to the other shaft'),
 S('T_1,\\ T_2,\\ T_i,\\ T_{seg}', 'internal torque in segment 1, 2, \\(i\\)', 'T_1 | T_2 | T_i | T_{seg}'),
 S('T_{AB},\\ T_{BC},\\dots', 'internal torque in segment \\(AB\\), \\(BC\\), …', 'T_{AB} | T_{AC} | T_{BC} | T_{CB} | T_{CD}'),
 S('T_{applied}', 'an applied torque'),
 S('T_{max}', 'largest torque allowed'),
 S('T_s,\\ T_a', 'torque carried by the bar (steel) / by the tube (aluminium)', 'T_s | T_a'),
 S('T_p,\\ T_{pin}', 'couple passed through the pin \\(=Vd\\)', 'T_p | T_{pin}'),
 S('G_i,\\ G_1,\\ G_2,\\ G_s,\\ G_a', 'shear modulus of part \\(i\\) (1, 2; steel, aluminium)', 'G_i | G_j | G_1 | G_2 | G_s | G_a'),
 S('J_i,\\ J_1,\\ J_2,\\ J_s,\\ J_a', 'polar moment of part \\(i\\) (1, 2; bar, tube)', 'J_i | J_j | J_1 | J_2 | J_s | J_a'),
 S('J_{AB},\\ J_{BC},\\dots', 'polar moment of segment \\(AB\\), \\(BC\\), …', 'J_{AB} | J_{AC} | J_{BC} | J_{CD} | J_{CE}'),
 S('I_y,\\ I_z', 'second moments of area about \\(y\\), \\(z\\) (\\(J=I_y+I_z\\))', 'I_y | I_z'),
 S('L_i,\\ l_1,\\ l_2', 'length of segment \\(i\\) (1, 2)', 'L_i | l_1 | l_2'),
 S('L_{AB},\\ L_{BC},\\ L_{CD}', 'length of segment \\(AB\\), \\(BC\\), \\(CD\\)', 'L_{AB} | L_{BC} | L_{CD}'),
 S('d_o,\\ d_i', 'outer and inner diameter (hollow shaft)', 'd_o | d_i'),
 S('d_1,\\ d_2,\\ d_{AB},\\ d_{CD}', 'diameter of segment 1, 2, \\(AB\\), \\(CD\\)', 'd_1 | d_2 | d_{AB} | d_{CD}'),
 S('d_{min}', 'smallest safe diameter'),
 S('d_{pin},\\ A_{pin}', 'pin diameter; pin cross-section area', 'd_{pin} | A_{pin}'),
 S('V', 'shear force on the pin'),
 S('F', 'force between the gear teeth'),
 S('r_B,\\ r_C', 'radius of gear \\(B\\), gear \\(C\\)', 'r_B | r_C'),
 S('k_t', 'torsional stiffness \\(T/\\varphi=GJ/L\\)'),
 S('i', 'segment number'), S('t', 'wall thickness'), S('m', 'metre (in the unit)'),
]
D['S6'] += [S('o', 'unused label', 'o', n=[], g=['S6-1'])]
D['S7'] += [
 S('\\beta', 'angle of the weld from a transverse plane (\\(2\\beta\\) on Mohr\'s circle)'),
 S('\\sigma,\\ \\tau', 'normal and shear stress', '\\sigma | \\tau'),
 S('\\sigma_1,\\ \\sigma_2,\\ \\sigma_3', 'principal stresses: hoop, longitudinal, radial', '\\sigma_1 | \\sigma_2 | \\sigma_3 | \\sigma_{1,2,3}'),
 S('\\sigma_\\varphi,\\ \\sigma_t', 'other names for the hoop (sphere membrane) stress', '\\sigma_\\varphi | \\sigma_t | \\sigma_{varphi}'),
 S('\\sigma_a,\\ \\sigma_b', 'two principal stresses being compared', '\\sigma_a | \\sigma_b'),
 S('\\sigma_r', 'radial stress (≈ 0 in a thin wall; \\(-p\\) on the inside)'),
 S('\\sigma_x,\\ \\sigma_y,\\ \\sigma_z,\\ \\tau_{xy}', 'stresses on the \\(x\\) (axial), \\(y\\) (hoop), \\(z\\) faces', '\\sigma_y | \\sigma_z | \\tau_{xy}'),
 S("\\sigma_{y'},\\ \\tau_{x'y'}", 'stresses on the turned (weld) faces', "\\sigma_{y'} | \\tau_{x'y'}"),
 S("x,\\ y,\\ x',\\ y'", 'axes along the vessel axis and round the hoop; turned axes', "x | y | x' | y'"),
 S('\\sigma_w,\\ \\tau_w,\\ \\sigma_{\\parallel}', 'normal and shear stress on the weld; stress along it', '\\sigma_w | \\tau_w | \\sigma_{parallel}'),
 S('\\sigma_{max}', 'largest principal stress'),
 S('\\tau_{in},\\ \\tau_{out},\\ \\tau_{abs}', 'maximum shear in the wall\'s plane, out of plane, absolute', '\\tau_{in} | \\tau_{out} | \\tau_{abs}'),
 S('\\sigma_{sphere}', 'stress in a sphere \\(=pr/2t\\)'),
 S('\\sigma_s,\\ \\sigma_{st},\\ \\sigma_{steel}', 'stress in the steel', '\\sigma_s | \\sigma_{st} | \\sigma_{steel}'),
 S('\\sigma_{br},\\ \\sigma_{brass},\\ \\sigma_{al}', 'stress in the brass / aluminium', '\\sigma_{br} | \\sigma_{brass} | \\sigma_{al}'),
 S('\\sigma_i,\\ E_i,\\ E_1,\\ E_2,\\ t_1,\\ t_2', 'hoop stress, modulus and thickness of tube \\(i\\) (1, 2)', '\\sigma_i | E_i | E_1 | E_2 | t_1 | t_2'),
 S('t_{st},\\ t_{br},\\ t_{in},\\ t_{out}', 'wall thickness of the steel, brass, inner, outer tube', 't_{st} | t_{br} | t_{in} | t_{out}'),
 S('\\sigma_{out}', 'hoop stress in the outer tube'),
 S('\\bar p', 'interface (contact) pressure between the tubes', '\\bar p'),
 S('\\delta', 'radial interference of the shrink fit', '\\delta | \\delta \\delta'),
 S('\\sigma_{allow},\\ \\tau_{allow}', 'allowable normal / shear stress', '\\sigma_{allow} | \\tau_{allow}'),
 S('\\sigma_{init},\\ \\sigma_{avail}', 'bolt stress from the pretension; what is left for the pressure', '\\sigma_{init} | \\sigma_{initial} | \\sigma_{avail} | \\sigma_{available}'),
 S('A_b,\\ F_b', 'area of one bolt; force one bolt can carry', 'A_b | F_b'),
 S('n', 'number of bolts or rivets'),
 S('s', 'rivet pitch (spacing)'),
 S('p_{max}', 'largest allowed pressure'),
 S('F', 'total force from the pressure on the lid'),
 S('F_p,\\ F_w', 'pressure force on the cut; force held by the wall', 'F_p | F_w'),
 S('F_x,\\ F_y', 'force components', 'F_x | F_y'),
 S('D,\\ D_o,\\ d', 'diameter (outside \\(D_o\\))', 'D | D_o | d'),
 S('r_i,\\ r_m', 'inner radius; mean radius', 'r_i | r_m'),
 S('\\Delta d,\\ \\Delta L,\\ \\Delta l,\\ \\Delta V', 'change in diameter, length, volume', '\\Delta d | \\Delta L | \\Delta l | \\Delta V'),
 S('V', 'internal volume'), S('L', 'length of the cylinder'),
 S('\\Delta r_{cyl},\\ \\Delta r_{cap}', 'radial growth of the cylinder and of the cap', '\\Delta r_{cyl} | \\Delta r_{cap}'),
 S('t_{cap}', 'thickness of the end cap'),
 S('C,\\ R', 'centre and radius of Mohr\'s circle', 'C | R'),
 S('L,\\ H,\\ W', 'points on Mohr\'s circle: longitudinal, hoop, weld face', 'H | W', n=['s8'], g=['S7-3']),
]

D['C1'] += [
 S('r', 'target (set point, reference): the value we want'),
 S('y,\\ y_{m}', 'output: the quantity being controlled; \\(y_m\\) its measured value', 'y | y_{m}'),
 S('y_0,\\ y_{infty},\\ y_{peak}', 'output at the start, finally (steady state), and at its highest', 'y_0 | y_{infty} | y_{peak}'),
 S('h,\\ h_{m}', 'water level in the tank; measured level', 'h | h_{m}'),
 S('T_{m}', 'measured temperature'),
 S('t,\\ \\Delta t', 'time; time step between controller updates', 't | \\Delta t'),
 S('u_{P},\\ u_{D},\\ I', 'the P, D and I parts of the command \\(u\\)', 'u_{P} | u_{D} | I | \\Delta I'),
 S('u_{infty}', 'steady (final) command'), S('u_{calc}', 'command as calculated (before any limit)'),
 S('u_k,\\ e_k,\\ I_k', 'command, error and integral at update number \\(k\\) (\\(k-1\\): the update before)', 'u_k | e_k | e_{k-1} | I_k | I_{k-1}'),
 S('e_{ss}', 'steady-state error: the error left once everything settles'),
 S('G', 'plant gain: steady output per unit command'),
 S('A', 'cross-sectional area of the tank'),
 S('q,\\ q_{in},\\ q_{out}', 'water flow rate (in, out)', 'q | q_{in} | q_{out}'),
 S('J,\\ B', 'moment of inertia; damping (friction) coefficient', 'J | B'),
 S('\\theta,\\ \\Theta,\\ \\Theta_r', 'angle (output); its Laplace transform; Laplace transform of the target angle', '\\theta | \\Theta | \\Theta_r'),
 S('s', 'Laplace variable'),
 S('\\sigma', 'decay rate \\(\\zeta\\omega_n\\)'),
 S('\\omega,\\ j', 'frequency (rad/s); \\(\\sqrt{-1}\\)', '\\omega | j'),
]
D['C1'] += [S('h_{infty}', 'final (steady) water level')]

D['C2'] = [e for e in D['C2'] if e not in (Gs, Dc, Hs, Ls, Ts, RY)] + [
 S('G(s),\\ G', 'plant transfer function (output ÷ input, Laplace domain); for a first-order plant, its gain', 'G'),
 S('G_1,\\ G_2', 'two blocks in series / parallel', 'G_1 | G_2'),
 S('G_d(s)', 'disturbance map: how the disturbance reaches the output \\(=G/(1+CG)\\)', 'G_d'),
 S('G_N(s)', 'the plant block printed in that paper\'s figure', 'G_N'),
 S('C(s),\\ D_c(s)', 'controller transfer function', 'C | D_c', n=None, g=None),
 S('n_c,\\ d_c', 'numerator and denominator of the controller', 'n_c | d_c'),
 S('n,\\ d', 'numerator and denominator of the loop transfer function', 'n | d', n=['s13', 's11', 's12', 's15', 's10'], g=['C2-2', 'C2-5', 'checklist', 'C2-6', 'C2-7']),
 S('H(s)', 'feedback (sensor) transfer function', 'H'),
 S('L(s),\\ L_0(s)', 'loop transfer function: product of every block once round the loop (\\(L_0\\): with the gain taken out)', 'L | L_0'),
 S('\\mathcal L', 'Laplace transform', n=[], g=[]),
 S('T(s)', 'closed-loop transfer function \\(=L/(1+L)\\)', 'T', n=None, g=['C2-2', 'C2-4', 'C2-5', 'C2-6']),
 S('T_R,\\ T_D,\\ T_T', 'transfer function from the target / from the disturbance; the tacho (speed-feedback) gain', 'T_R | T_D | T_T'),
 S('S(s)', 'sensitivity \\(=1/(1+L)\\)', 'S'),
 S('R,\\ r', 'target (reference) signal: in time \\(r(t)\\), Laplace \\(R(s)\\)', 'R | r', n=None, g=None),
 S('Y,\\ y', 'output: in time \\(y(t)\\), Laplace \\(Y(s)\\)', 'Y | y'),
 S('Y_R,\\ Y_D', 'part of the output caused by the target / by the disturbance', 'Y_R | Y_D'),
 S('y_{ss}', 'steady-state (final) value of the output'),
 S('E,\\ e,\\ \\dot e', 'error \\(=\\) target − output (and its rate of change)', 'E | e | \\dot e'),
 S('D,\\ W', 'disturbance input (Laplace)', 'D | W'),
 S('U,\\ u', 'input (command) to the plant', 'U | u'),
 S('\\Delta u', 'size of the step in the input'),
 S('\\Delta y_{infty}', 'final change of the output after the step'),
 S('X,\\ x', 'position of the mass (Laplace \\(X(s)\\))', 'X | x'),
 S('\\dot x,\\ \\ddot x,\\ v', 'velocity and acceleration of the mass', '\\dot x | \\ddot x | v'),
 S('x_1,\\ x_2,\\ \\dot x_1,\\ \\dot x_2', 'state variables (position and velocity) and their rates', 'x_1 | x_2 | \\dot x_1 | \\dot x_2'),
 S('x_0,\\ v_0', 'starting position and velocity', 'x_0 | v_0'),
 S('x_{eq},\\ F_{eq}', 'equilibrium position; force needed to hold it', 'x_{eq} | F_{eq}'),
 S('x_{infty},\\ x_{peak},\\ x_{max}', 'final, peak, largest displacement', 'x_{infty} | x_{peak} | x_{max}'),
 S('F,\\ F_{peak},\\ F_{max}', 'actuator force (its peak / largest value)', 'F | F_{peak} | F_{max}'),
 S('t_{rec}', 'recovery time'),
 S('m,\\ c,\\ k', 'mass, damping coefficient, spring stiffness', 'm | c | k'),
 S('c_{cr}', 'critical damping \\(2\\sqrt{km}\\)'),
 S('J,\\ B', 'moment of inertia; rotational damping', 'J | B'),
 S('\\theta,\\ \\dot\\theta,\\ \\ddot\\theta,\\ \\Theta,\\ \\Omega', 'angle, angular speed and acceleration; Laplace of angle, of speed', '\\theta | \\dot\\theta | \\ddot\\theta | \\Theta | \\Omega | \\Theta_r'),
 S('T_c', 'torque from the controller'),
 S('A,\\ A_1,\\ A_2', 'tank cross-sectional area (tank 1, 2)', 'A | A_1 | A_2', n=['wfrun', 's22'], g=['C2-1', 'C2-2', 'C2-3', 'C2-5', 'C2-6']),
 S('h,\\ h_1,\\ h_2,\\ H_1,\\ \\bar H_1', 'tank level (small change \\(h\\), total \\(H\\), steady \\(\\bar H\\))', 'h | h_1 | h_2 | H_1 | \\bar H_1 | \\dot h | \\Delta h'),
 S('q,\\ q_i,\\ q_o,\\ q_1,\\ Q,\\ Q_i', 'water flow rates: in, out, between tanks (Laplace \\(Q\\))', 'q | q_i | q_o | q_1 | Q | Q_i', n=['wfrun'], g=['C2-1', 'C2-3', 'C2-6']),
 S('R,\\ R_1,\\ R_2', 'valve resistance (head ÷ flow)', 'R_1 | R_2'),
 S('K,\\ T', 'gain and time constant of a first-order plant \\(K/(Ts+1)\\)', 'K | T', n=[], g=['C2-1', 'C2-3']),
 S('K_1,\\ K_3', 'controller and loop gains in the figure', 'K_1 | K_3'),
 S('K_a,\\ K_{pos},\\ K_{acc}', 'position, velocity, acceleration error constants', 'K_a | K_{pos} | K_{acc}'),
 S('I,\\ \\dot I', 'integral part of the force, and its rate', 'I | \\dot I'),
 S('D_{cl}(s)', 'closed-loop denominator (characteristic polynomial)', 'D_{cl}'),
 S('a,\\ b,\\ p,\\ q', 'coefficients (or pole/zero values) in a factor or quadratic', 'a | b | p | q', n=None, g=None),
 S('a_0,\\dots,a_n,\\ b_1,\\ b_2', 'coefficients of the characteristic polynomial; Routh-array entries', 'a_0 | a_1 | a_2 | a_3 | a_n | a_{n-1} | a_{n-2} | a_{n-3} | a_{n-4} | a_{n-5} | b_1 | b_2'),
 S('\\alpha,\\ \\beta', 'real and imaginary parts of a complex pole pair', '\\alpha | \\beta'),
 S('c_1,\\ c_2,\\ c_i', 'partial-fraction coefficients', 'c_1 | c_2 | c_i'),
 S('p_1,\\dots,p_n,\\ p_{1,2}', 'poles (roots of the denominator)', 'p_1 | p_i | p_n | p_{1,2}'),
 S('M,\\ N', 'numerator constants in partial fractions', 'M | N', n=[], g=['C2-3', 'C2-6', 'C2-7']),
 S('N_d,\\ Q_d', 'numerator and denominator of the disturbance map', 'N_d | Q_d'),
 S('Z,\\ P,\\ P_r,\\ N', 'Nyquist count: closed-loop poles in the right half-plane = open-loop ones + clockwise wraps of −1', 'Z | P | P_r | N', n=None, g=['C2-9', 'checklist']),
 S('\\omega,\\ j', 'frequency (rad/s); \\(\\sqrt{-1}\\)', '\\omega | j'),
 S('\\omega_{gc},\\ \\omega_{pc}', 'gain-crossover and phase-crossover frequencies', '\\omega_{gc} | \\omega_{pc}'),
 S('\\varepsilon', 'small number replacing a zero in the Routh array'),
 S('\\theta,\\ \\varphi', 'angle of the pole from the real axis', '\\varphi'),
 S('z', 'shifted variable \\(s=z-\\sigma\\)'),
 S('f,\\ g', 'general time functions (linearity of the transform)', 'f | g'),
 S('t_0,\\ t_1', 'times at which inputs start', 't_0 | t_1'),
 S('w', 'unit-step weight in the error table'),
 S('\\tau', 'dummy time variable inside the integral'),
 S('t', 'time'), S('i', 'index of a pole'),
 S('\\Delta', '"change in"'),
]
D['C2'] += [S('d,\\ d_0', 'disturbance force (the constant load \\(d_0\\))', 'd | d_0', n=['s0', 's1', 's2', 's3', 's12', 's14', 's16', 's27', 'wf', 'wfrun'] + [f's{i}' for i in range(4, 32)], g=[]),
            S('A,\\ B,\\ C', 'partial-fraction coefficients', 'A | B', n=['s7', 's5', 's6'], g=[]),
            S('o', 'subscript "out" (outflow)', 'o', n=[], g=['C2-1'])]
D['D1'] += [S('T_{max}', 'largest tension in the cable (at the lowest point)'),
            S('\\alpha_{min},\\ \\mu_{min}', 'smallest slope angle / friction coefficient that does the job', '\\alpha_{min} | \\mu_{min}'),
            S('\\dot y_{max},\\ \\ddot y_{max}', 'largest speed and acceleration of the vibrating mass', '\\dot y_{max} | \\ddot y_{max}'),
            S('v_{max},\\ v_{min}', 'highest and lowest speed that keep the car on the bend', 'v_{max} | v_{min}')]
D['D2'] += [S('\\mu_{s,min}', 'smallest static friction coefficient for rolling without slip')]
D['D3'] += [S('P_{max}', 'largest payload'), S('V_{infty}', 'speed left over far from Earth'),
            S('a_{fire},\\ a_{start},\\ a_{end},\\ a_{burnout}', 'acceleration when the engine fires / at the start / at the end of the burn', 'a_{fire} | a_{start} | a_{end} | a_{burnout}')]
D['PREV'] += [S('v_{max}', 'largest speed of the vibrating mass')]
D['S2'] += [S('M_1', 'an applied couple', n=['s1'], g=[]), S('M_{max}', 'largest bending moment')]

# a bare Δ entry should only show where Δ is used alone, e.g. Δ(mv)
for _k, _L in D.items():
    D[_k] = [(e[0], e[1], r'\\Delta(?=\s*[(\[]|\s*\\left|\s*$)', *e[3:]) if e[0] == '\\Delta' else e for e in _L]
D['D3'] += [S('\\Delta v_1,\\ \\Delta v_2', 'speed gained in stage 1 / stage 2 (or at burn 1 / burn 2 of a transfer)', '\\Delta v_1 | \\Delta v_2'), S('\\Delta v_{stages}', 'total speed gained by all the stages')]
D['C2'] += [S('h_{out}', 'level of the outlet tank (tank 2)'), S('K_E', 'misprint in the paper for the controller gain \\(K_c\\)')]
D['S1'] += [S('W', 'weight of the body'), S('A_2', 'a second point on the same line of action', n=['s2'], g=[])]
D['S2'] += [S('V_{AB},\\ V_{BC},\\dots', 'shear force in segment \\(AB\\), \\(BC\\), …', 'V_{AB} | V_{BC} | V_{CD} | V_{DE}')]
D['S4'] += [S('A_4', 'area of piece 4')]
D['PREV'] += [S('N_A', 'teeth on the annulus', g=['D2-4'])]
D['D3'] += [S('L', 'lift from the rotor', n=['s8'], g=[])]
D['D3'] += [S('\\Delta v_{1\\ stage},\\ \\Delta v_{2\\ stages}', 'total speed gain with one stage / with two stages', '\\Delta v_{1 stage} | \\Delta v_{2 stages}')]
D['PREV'] += [S('|a|_{40\\ km}', 'deceleration at 40 km altitude', 'a_{40 km}', g=RN)]
