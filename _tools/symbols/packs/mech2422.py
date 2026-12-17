# MECH2422 Engineering Materials symbol dictionary (see README)
import re
def LEC(name):
    _patch()
    m = re.match(r'(note|guide)-([ABCabc][1-6])\.html$', name)
    if m: return m.group(2).upper() + ('' if m.group(1) == 'note' else 'g')
    if name == 'guide-prev.html': return 'PREV'
    return None

# Units and labels inside \text{...} (\text{m}, \text{J s}, \text{C}) are not symbols. build.py strips only
# \u/\mathrm/\textrm, so wrap its MATH regex (this pack's run only) to blank \text{...} contents.
import sys as _sys
_TXT = re.compile(r'\\text\s*\{[^{}]*\}')
class _Math:
    def __init__(self, rx): self.rx = rx
    def findall(self, s): return [(_TXT.sub(r'\\text{#}', a), _TXT.sub(r'\\text{#}', b)) for a, b in self.rx.findall(s)]
    def sub(self, *a, **k): return self.rx.sub(*a, **k)
def _patch():
    mm = _sys.modules.get('__main__')
    if mm is not None and hasattr(mm, 'MATH') and not isinstance(mm.MATH, _Math): mm.MATH = _Math(mm.MATH)

class Not:
    """sections filter: every note section except these"""
    def __init__(self, *s): self.s = set(s)
    def __contains__(self, x): return x not in self.s

_WB = r'(?<![A-Za-z\\_^])'
def _guard(rx):
    """prefix every top-level alternative that starts with a letter (or a letter class) with a
    no-letter/backslash/subscript lookbehind, so e.g. a_c cannot match inside \\sigma_c"""
    alts, depth, cls, cur, i = [], 0, False, '', 0
    while i < len(rx):
        ch = rx[i]
        if ch == '\\': cur += rx[i:i + 2]; i += 2; continue
        if cls: cls = ch != ']'
        elif ch == '[': cls = True
        elif ch == '(': depth += 1
        elif ch == ')': depth -= 1
        elif ch == '|' and depth == 0: alts.append(cur); cur = ''; i += 1; continue
        cur += ch; i += 1
    alts.append(cur)
    return '|'.join(_WB + a if re.match(r'[A-Za-z]|\[[A-Za-z]', a) else a for a in alts)

def e(tex, meaning, rx, sec=None, scope='m'):
    if scope == 'm': rx = _guard(rx)
    return (tex, meaning, rx, scope) if sec is None else (tex, meaning, rx, scope, sec)

L = lambda c, extra='': sym(c, extra)          # lone letter
SUB = lambda base, s: base + r'_\{?' + s        # subscripted symbol

# ---------- shared ----------
DELTA = e('\\Delta', 'change in (final − initial), or a difference', r'\\Delta')
sig_  = e('\\sigma', 'engineering stress = force ÷ original area', r'\\sigma(?![_A-Za-z])')
eps_  = e('\\varepsilon', 'engineering strain = change in length ÷ original length', r'\\varepsilon(?![_A-Za-z])|\\epsilon(?![_A-Za-z])')
E_Y   = e('E', "Young's modulus: stiffness, stress ÷ strain in the elastic range", L('E', '_^*'))
G_sh  = e('G', 'shear modulus: shear stress ÷ shear strain', L('G', '_^*'))
F_    = e('F', 'applied force (load)', L('F', '_'))
A0    = e('A_0', 'original cross-sectional area', SUB('A', '0'))
Tm    = e('T_m', 'melting temperature (in kelvin for ratios)', SUB('T', 'm'))
T_K   = e('T', 'absolute temperature (K)', L('T', '_^*'))
R_gas = e('R', 'gas constant \\(=8.314\\ \\mathrm{J\\,mol^{-1}K^{-1}}\\)', L('R', '_'))
k_B   = e('k', "Boltzmann's constant \\(=1.38\\times10^{-23}\\ \\mathrm{J/K}\\) (\\(8.62\\times10^{-5}\\) eV/K)", L('k', '_'))
NA    = e('N_A', "Avogadro's number \\(=6.022\\times10^{23}\\ \\mathrm{mol^{-1}}\\)", '(?:' + SUB('N', 'A') + ')')
rho_d = e('\\rho', 'density (mass per volume)', r'\\rho(?![_A-Za-z])')
h_P   = e('h', "Planck's constant \\(=6.63\\times10^{-34}\\ \\mathrm{J\\,s}\\)", L('h', '_'))
nu_f  = e('\\nu', 'frequency of the light', r'\\nu(?![_A-Za-z])')
lam_w = e('\\lambda', 'wavelength', r'\\lambda(?![_A-Za-z])')
c_l   = e('c', 'speed of light \\(=3.00\\times10^{8}\\ \\mathrm{m/s}\\)', L('c'))
b_B   = e('\\mathbf b,\\ b', 'Burgers vector (and its length): the slip step one dislocation makes', r'\\mathbf\s*\{?b\b|' + L('b'))
t_ln  = e('\\mathbf t', 'dislocation line direction', r'\\mathbf\s*\{?t\b|\\hat\{?\\mathbf\s*\{?t')
tauR  = e('\\tau_R', 'resolved shear stress on the slip plane in the slip direction', SUB('\\\\tau', 'R'))
phi_s = e('\\phi', 'angle between the load axis and the slip-plane normal', r'\\phi(?![_A-Za-z])')
lam_s = e('\\lambda', 'angle between the load axis and the slip direction', r'\\lambda(?![_A-Za-z])')
W_frac= e('W_\\alpha,\\ W_L,\\dots', 'mass fraction of that phase (lever rule)', r'W_\{?(\\alpha|\\beta|L\b|\\gamma|\\theta|\\mathrm)')
C_comp= e('C_\\alpha,\\ C_L,\\dots', 'composition of that phase (read off the tie line)', r'C_\{?(\\alpha|\\beta|L\b|\\theta|\\gamma)')
C0    = e('C_0', 'overall alloy composition', SUB('C', '0'))
G_gibbs = e('G', 'Gibbs free energy \\(=H-TS\\): the system lowers it', L('G', '^*'))
H_ent = e('H', 'enthalpy (heat content)', L('H', '_'))
S_ent = e('S', 'entropy (disorder)', L('S', '_'))
sy    = e('\\sigma_y', 'yield strength', SUB('\\\\sigma', 'y'))
T1T2  = e('T_1,\\ T_2', 'the two temperatures being compared', SUB('T', '[12]'))

_A1n = 'principal quantum number (shell 1, 2, 3, …): sets the energy level'
A1 = [
 e('n', _A1n, L('n'), tuple('s%d' % i for i in range(12) if i != 3) + ('summary', 'mistakes', 'find-mistake', 'taster')),
 e('n', _A1n, r'n\s*-\s*1|n\^2|\(n,|n,\s*\\?\s*l|\\le\s*n|(?<![A-Za-z])ns(?![A-Za-z])|n\s*s\^|\(n\s*-'),
 e('n', 'number of moles \\(=m/M\\)', L('n'), ('s3',)),
 e('n', 'number of moles \\(=m/M\\)', r'n\s*=\s*m\s*/\s*M|n\s*=\s*\\frac\{m\}\{M\}'),
 e('l', 'orbital (angular momentum) quantum number: subshell shape, \\(0\\) to \\(n-1\\)', L('l')),
 e('m_l', 'magnetic quantum number: orbital orientation, \\(-l\\) to \\(+l\\)', SUB('m', 'l')),
 e('m_s', 'spin quantum number \\(\\pm\\tfrac12\\)', SUB('m', 's')),
 e('s,\\ p,\\ d,\\ f', 'subshell labels for \\(l=0,1,2,3\\); the superscript is the number of electrons in it', r'\d\s*[spdf](?![A-Za-z])|\)\s*[spdf](?![A-Za-z])'),
 e('Z', 'atomic number = number of protons', L('Z')),
 e('A', 'mass number = protons + neutrons', L('A', '_')),
 e('N', 'number of neutrons', L('N', '_')),
 e('q', 'charge number of the ion', L('q')),
 e('A_r', 'relative atomic mass (atomic weight)', SUB('A', 'r')),
 e('f_i,\\ m_i', 'abundance fraction and mass of isotope \\(i\\)', r'f_\{?i|m_\{?i'),
 e('m', 'mass', L('m', '_')),
 e('M', 'molar mass (g/mol)', L('M')),
 NA,
 e('E', 'energy (of a photon or of an electron level)', L('E', '_^')),
 e('E_n,\\ E_1,\\ E_2', 'energy of the electron in level \\(n\\) (Bohr model, \\(-13.6/n^2\\) eV)', r'E_\{?(n|[123])'),
 e('E^\\circ', 'standard electrode potential (V): + good at gaining electrons', r'E\^\{?\\circ'),
 h_P, nu_f, lam_w, c_l,
 e('\\mathcal R', 'Rydberg constant', r'\\mathcal\s*\{?R'),
 e('p', 'momentum \\(=mv\\)', r'(?<![A-Za-z0-9\\_^])p(?![A-Za-z_^])'),
 e('v', 'speed of the particle', L('v')),
 e('e,\\ V', 'electron charge and accelerating voltage', L('e') + '|' + L('V'), ('s5',)),
 e('\\gamma', 'relativistic factor (≈1 at low speed)', r'\\gamma'),
 e('\\Psi', 'wavefunction of the electron; \\(|\\Psi|^2\\) = probability density', r'\\Psi'),
 e('\\hat H', 'Hamiltonian: the energy operator', r'\\hat\s*\{?H'),
 e('\\hbar', '\\(h/2\\pi\\)', r'\\hbar'),
 e('r,\\ \\theta,\\ \\phi', 'spherical coordinates (distance and two angles) around the nucleus', r'\\theta|\\phi', ('s6',)),
 e('\\rho', 'density', r'\\rho'),
 DELTA,
]

A2 = [
 e('U(r)', 'potential energy of the atom pair at separation \\(r\\)', L('U', '_')),
 e('U_A,\\ U_R,\\ U_N', 'attractive, repulsive and net energy', r'U_\{?[ARN]\b'),
 e('U_{coh}', 'cohesive energy: depth of the well per bond', r'U_\{?coh'),
 e('r', 'distance between the two atom centres', L('r', '_')),
 e('r_0', 'equilibrium spacing: where \\(F=0\\) and \\(U\\) is lowest', r'r_\{?[0o]\b|r_[0o]'),
 e('F', 'force between the atoms \\(=dU/dr\\) (+ attractive here)', L('F', '_')),
 e('F_A,\\ F_R,\\ F_N', 'attractive, repulsive and net force', r'F_\{?[ARN]\b'),
 e('F_{max}', 'largest attractive force (at the inflection of \\(U\\)): the ideal strength', r'F_\{?\\?max'),
 e('E_0', 'bond energy: energy to pull the pair apart \\(=-U(r_0)\\)', r'E_\{?0'),
 e('A,\\ B', 'constants setting the size of the attractive and repulsive terms', L('A', '_') + '|' + L('B'), Not(*['s%d' % i for i in range(4, 16)])),
 e('m,\\ n', 'powers of \\(r\\) in the attractive and repulsive terms (\\(n\\gt m\\))', L('m') + '|' + L('n'), Not(*['s%d' % i for i in range(4, 16)])),
 e('\\rho', 'range constant of the exponential repulsion (Born-Mayer)', r'\\rho'),
 e('R', 'equilibrium spacing in the Born-Mayer form', L('R')),
 e('S', 'bond stiffness \\(=(d^2U/dr^2)_{r_0}\\)', L('S')),
 E_Y,
 e('\\sigma', 'stress ≈ force per atom ÷ \\(r_0^2\\)', r'\\sigma(?![_^*])', ('s3', 'taster', 'mistakes')),
 e('\\sigma,\\ \\pi', 'σ bond (head-on overlap) and π bond (side-on overlap); * = antibonding', r'\\sigma_|\\sigma\^\*|\\pi_|\\pi\^\*', Not('s3')),
 e('\\varepsilon', 'strain \\(=\\Delta r/r_0\\)', r'\\varepsilon'),
 Tm,
 e('X,\\ X_A,\\ X_B', 'electronegativity (Pauling scale) of atom A, B', L('X', '_') + r'|X_\{?[A-Z]'),
 e('N_b,\\ N_a', 'electrons in bonding and antibonding molecular orbitals', r'N_\{?[ab]\b'),
 e('s,\\ p,\\ d,\\ f', 'subshell labels; superscript = electrons in it', r'\d\s*[spdf](?![A-Za-z])'),
 e('x,\\ y,\\ z', 'axes; \\(z\\) is the bond axis', L('z')),
 DELTA,
]

A3 = [
 e('a', 'lattice parameter: edge length of the unit cell', L('a', '_')),
 e('b', 'second lattice parameter (cell edge along \\(y\\))', L('b'), ('s8', 's9', 's11')),
 e('c', 'lattice parameter along the third axis (height of the hexagonal cell; ideal \\(c/a=1.633\\))', L('c')),
 e('\\alpha,\\ \\beta,\\ \\gamma', 'angles between the cell axes', r'\\alpha|\\beta|\\gamma', ('s8',)),
 e('R', 'atomic radius', L('R')),
 e('r', 'atomic radius', L('r'), ('s2',)),
 e('n', 'number of atoms per unit cell', L('n'), ('s3', 's4', 's5', 'taster', 'summary', 'find-mistake')),
 e('n', 'number of atoms per unit cell', r'n\s*A|n\\cdot|' + L('n') + r'\s*=\s*[246]'),
 e('n', 'order of reflection (1, 2, …)', r'n\\lambda', ('s0', 's12', 'summary', 'mistakes', 'find-mistake')),
 e('n', 'factor that clears fractions to whole-number indices', L('n'), ('s9',)),
 e('N', 'number of atoms in the cell', L('N')),
 e('A', 'atomic weight (g/mol)', L('A', '_')),
 e('V_C', 'volume of the unit cell', SUB('V', 'C') + '|' + L('V')),
 NA,
 e('\\rho', 'theoretical density \\(=nA/(V_CN_A)\\)', r'\\rho'),
 e('h', 'height of the tetrahedron between close-packed layers', L('h'), ('s4',)),
 e('h', 'height of the tetrahedron between close-packed layers', r'h\s*=\s*\\sqrt'),
 e('q,\\ r,\\ s', 'fractional coordinates of a point (multiples of \\(a,b,c\\))', L('q') + '|' + L('r') + '|' + L('s'), ('s9',)),
 e('x,\\ y,\\ z', 'coordinates / axes of the cell', L('x', '_') + '|' + L('y', '_') + '|' + L('z', '_')),
 e('x_1,\\ x_2,\\dots', 'coordinates of the tail and head points', r'[xyz]_\{?[12]'),
 e('[uvw]', 'direction indices', L('u') + '|' + L('w')),
 e('[uvtw]', 'Miller-Bravais direction indices (hexagonal, \\(t=-(u+v)\\))', L('t'), ('s10', 'summary')),
 e('a_1,\\ a_2,\\ a_3', 'the three basal axes of the hexagonal cell', r'a_\{?[123]'),
 e('(hkl)', 'Miller indices of a plane: reciprocals of its intercepts, cleared', L('h') + '|' + L('k') + '|' + L('l'), ('s11', 's12', 'summary', 'mistakes', 'find-mistake', 'taster')),
 e('(hkl)', 'Miller indices of a plane: reciprocals of its intercepts, cleared', r'\(hkl\)|h\^2|hkl|\(h\+k'),
 e('(hkil)', 'hexagonal plane indices, \\(i=-(h+k)\\)', L('i')),
 e('x_0,\\ y_0,\\ z_0', 'intercepts of the plane on the axes', r'[xyz]_\{?0'),
 e('d_{hkl}', 'spacing between neighbouring \\((hkl)\\) planes \\(=a/\\sqrt{h^2+k^2+l^2}\\)', r'd_\{?hkl|' + L('d')),
 e('\\lambda', 'X-ray wavelength', r'\\lambda'),
 e('\\theta', 'Bragg angle (\\(2\\theta\\) = diffraction angle)', r'\\theta'),
 e('\\mathbf b', 'Burgers vector', r'\\mathbf\s*\{?b\b|' + L('b'), ('s0', 's14', 'mistakes', 'summary')),
 t_ln,
 e('\\tau', 'shear stress', r'\\tau'),
 e('\\alpha,\\ \\gamma', 'phases (allotropes) of iron: α BCC, γ FCC', r'\\rho_\\alpha|\\rho_\\gamma|\\rho_\{\\alpha|\\rho_\{\\gamma', None),
]

B1 = [
 sig_, e('\\sigma_T', 'true stress \\(=F/A_i\\)', SUB('\\\\sigma', 'T')), sy,
 e('\\sigma_{UTS}', 'ultimate tensile strength: peak of the curve', SUB('\\\\sigma', 'UTS')),
 e('\\sigma_{ideal}', 'ideal (theoretical) strength of a perfect crystal', SUB('\\\\sigma', 'ideal')),
 eps_, E_Y, G_sh, F_, A0,
 e('A_i,\\ l_i', 'instantaneous area and length', r'[Al]_\{?i'),
 e('A_f,\\ l_f', 'area and length at fracture', r'[Al]_\{?f'),
 e('l_0,\\ L_0', 'original (gauge) length', r'[lL]_\{?0'),
 e('\\delta', 'elongation (change in length)', r'\\delta'),
 e('\\gamma', 'shear strain \\(=\\tan\\theta\\)', r'\\gamma'),
 e('\\theta', 'shear angle', r'\\theta', ('s1',)),
 e('\\theta', 'angle of the slip plane or slip direction', r'\\theta', Not('s1')),
 e('\\tau', 'shear stress', r'\\tau(?!_)'),
 e('\\tau_{max}', 'shear stress needed to slip a perfect crystal', SUB('\\\\tau', '\\\\?max')),
 tauR,
 e('\\tau_{CRSS}', 'critical resolved shear stress: \\(\\tau_R\\) at which slip starts', SUB('\\\\tau', 'CRSS')),
 phi_s, lam_s,
 e('m', 'Schmid factor \\(=\\cos\\phi\\cos\\lambda\\) (≤ 0.5)', L('m') + '|' + SUB('m', '[12]\\b'), Not('s3', 's13', 'summary')),
 e('m', 'Schmid factor \\(=\\cos\\phi\\cos\\lambda\\) (≤ 0.5)', r'm\s*\\sigma|/m\b|=\s*m\b'),
 e('M', 'Taylor factor (≈3.1 for FCC) for polycrystals', L('M')),
 e('\\mathbf n,\\ \\mathbf d', 'slip-plane normal and slip direction vectors', r'\\mathbf\s*\{?[nd]\b'),
 e('\\mathbf L', 'load (tensile) axis', r'\\mathbf\s*\{?L\b'),
 e('A_s', 'area of the slip plane \\(=A/\\cos\\phi\\)', SUB('A', 's')),
 e('F_s', 'shear component of the force along the slip direction', SUB('F', 's')),
 e('\\psi', 'angle of the load axis in the projection', r'\\psi'),
 e('S', 'bond stiffness \\(=d^2U/dr^2\\) at \\(r_0\\)', L('S')),
 e('r_0,\\ a_0', 'equilibrium atom spacing', r'[ra]_\{?0'),
 e('a', 'spacing between slip planes', L('a', '_')),
 e('x', 'shear displacement of one plane over the next', L('x')),
 e('U,\\ A,\\ B,\\ m,\\ n', 'bond energy curve \\(U=-A/r^m+B/r^n\\) and its constants', L('U') + '|' + L('B') + '|' + L('m') + '|' + L('n'), ('s3',)),
 e('d', 'specimen diameter', L('d'), ('s1',)),
 b_B, t_ln,
 e('f', 'force per unit length on a dislocation \\(=\\tau b\\)', L('f')),
 e('C_1,\\ C_1\'', 'weight percent and atom percent of element 1', SUB('C', '1') + '|' + SUB('C', 'C')),
 e('m_1,\\ m_2', 'masses of elements 1 and 2', SUB('m', '[12]'), ('s13', 'summary')),
 e('n_{m1}', 'number of moles of element 1 \\(=m_1/A_1\\)', r'n_\{?(m|C|Fe)'),
 e('k_y', 'Hall-Petch coefficient', SUB('k', 'y')),
 DELTA,
]

B2 = [
 T_K, Tm,
 e('\\Delta T', 'supercooling \\(=T_m-T\\)', r'\\Delta\s*T(?!_)'),
 G_gibbs, H_ent, e('S', 'entropy (disorder)', L('S', '_(')),
 e('E', 'internal energy', L('E')),
 e('\\Delta G_v', 'free-energy change per unit volume on solidifying (negative below \\(T_m\\))', r'G_\{?[vV\\]'),
 e('\\Delta G_S', 'surface-energy cost of the nucleus', SUB('G', 'S')),
 e('\\Delta G_T', 'total free-energy change for a nucleus of radius \\(r\\)', SUB('G', 'T')),
 e('\\Delta G^*', 'nucleation barrier: height of \\(\\Delta G_T\\) at \\(r^*\\)', r'G\^\*|G\^\{\*'),
 e('\\Delta H_f', 'latent heat of fusion per volume', SUB('H', 'f')),
 e('\\Delta S_f', 'entropy of fusion', SUB('S', 'f')),
 e('r,\\ r^*', 'radius of the nucleus; \\(r^*\\) = critical radius', L('r')),
 e('\\gamma', 'solid-liquid surface energy per unit area', r'\\gamma'),
 e('\\theta,\\ S(\\theta)', 'wetting angle and the shape factor that cuts the barrier', r'\\theta|S\(\\theta'),
 e('J', 'diffusion flux: atoms (or kg) crossing unit area per second', L('J')),
 e('D', 'diffusion coefficient (diffusivity)', L('D', '_') + '|' + SUB('D', '[12]')),
 e('D_0', 'pre-exponential factor (temperature-independent)', SUB('D', '0')),
 e('Q_d', 'activation energy for diffusion', SUB('Q', 'd')),
 R_gas, k_B,
 e('C', 'concentration', L('C', '_') + '|' + SUB('C', '[12]')),
 e('x', 'position (distance) through the material', L('x') + '|' + SUB('x', '[12]'), ('s10', 'mistakes', 'find-mistake')),
 e('x', 'shorthand for the exponent \\(-\\frac{Q_d}{R}(\\frac1{T_2}-\\frac1{T_1})\\)', L('x'), ('s11', 'summary', 'taster')),
 e('x', 'position (distance) through the material', r'dC/dx|x_\{?[12]'),
 T1T2,
 e('a', 'lattice parameter', L('a')),
 e('\\ell,\\ t_b', 'diffusion distance and the time to cross it \\(\\approx\\ell^2/6D\\)', r'\\ell|t_\{?b'),
 e('t', 'time', L('t')),
 e('A', 'area', L('A')),
 e('V', 'volume', L('V')),
 DELTA,
]

B3 = [
 C0, C_comp,
 e('C', 'composition (wt% of the second element)', L('C', '_') + '|' + SUB('C', '[123]')),
 e('C_E', 'eutectic composition', SUB('C', 'E')),
 e('C_{\\alpha E},\\ C_{\\beta E}', 'compositions of α and β at the eutectic temperature', r'C_\{\\(alpha|beta)\s*E'),
 W_frac,
 e('W_1,\\ W_2', 'fractions of the two phases at the ends of the tie line', SUB('W', '[12]')),
 e('W_e', 'fraction of eutectic microconstituent (= liquid just above \\(T_E\\))', SUB('W', 'e')),
 e("W_{\\alpha'}", 'fraction of primary (proeutectic) α', r"W_\{\\alpha'|W_\{\s*\\alpha'"),
 e('M_L,\\ M_\\alpha', 'mass of each phase', r'M_\{?(L|\\alpha)'),
 e('L', 'liquid phase', L('L', '(')),
 e('\\alpha,\\ \\beta', 'solid phases (solid solutions)', r'\\alpha|\\beta'),
 e('\\gamma,\\ \\delta,\\ \\varepsilon,\\ \\theta', 'other solid phases on the diagram', r'\\gamma|\\delta|\\epsilon|\\varepsilon|\\theta'),
 e('T', 'temperature', L('T', '_')),
 e('T_E', 'eutectic temperature', SUB('T', 'E')),
 e('T_A,\\ T_B,\\ T_D', 'temperatures at points on the cooling path', SUB('T', '[ABD]')),
 e('R,\\ S', 'lengths of the two arms of the tie line (lever rule)', L('R') + '|' + L('S'), ('s4', 'find-mistake')),
 e('X_\\alpha,\\ X_M', 'phase-fraction labels on the tie line', r'X_\{?(\\alpha|M)'),
 e('k', 'partition coefficient \\(C_\\alpha/C_L\\)', L('k')),
 e('m_A,\\ m_B', 'masses of components A and B', SUB('m', '[AB]')),
 e('S', 'solid (sugar)', L('S'), ('s1',)),
 e('G,\\ H,\\ S', 'Gibbs free energy, enthalpy, entropy', L('G', '_') + '|' + L('H', '_') + '|' + L('S', '_'), ('s9', 'summary', 'taster')),
 e('\\Delta G_{mix},\\ \\Delta H_{mix},\\ \\Delta S_{mix}', 'free energy, enthalpy and entropy of mixing', r'[GHS]_\{?mix'),
 e('G_A,\\ G_B', 'free energies of pure A and pure B', SUB('G', '[AB]')),
 e('x', 'mole fraction of B', L('x'), ('s9', 'taster')),
 e('\\Omega', 'interaction parameter (+ = A-B bonds disfavoured)', r'\\Omega'),
 e('T_c', 'critical temperature of the miscibility gap \\(=\\Omega/2R\\)', SUB('T', 'c')),
 e('R', 'gas constant \\(=8.314\\ \\mathrm{J\\,mol^{-1}K^{-1}}\\)', L('R'), ('s9', 'taster')),
 e('R', 'gas constant \\(=8.314\\ \\mathrm{J\\,mol^{-1}K^{-1}}\\)', r'-R\s*\\?l?e?f?t?\[|=\\Omega/2R'),
 e('F_W,\\ F_V', 'weight fraction and volume fraction', SUB('F', '[WV]')),
 e('\\rho', 'density of the phase', r'\\rho'),
 e('P', 'pressure', L('P')),
 DELTA,
]

B4 = [
 b_B, t_ln,
 e('\\tau', 'shear stress (on the slip plane)', r'\\tau(?![_A-Za-z])'),
 tauR, phi_s, lam_s,
 e('\\sigma', 'applied normal stress', r'\\sigma(?![_A-Za-z])'),
 e('f', 'force per unit length on a dislocation \\(=\\tau b\\) (Peach-Koehler)', L('f')),
 e('l_1,\\ l_2', 'sides of the slipped area', SUB('l', '[12]')),
 e('W_1,\\ W_2', 'work done by the stress, and by the force on the line', SUB('W', '[12]') + '|' + L('W')),
 e('\\tau_i', 'Peierls-Nabarro (lattice friction) stress', SUB('\\\\tau', 'i')),
 e('w', 'dislocation width', L('w')),
 G_sh,
 e('\\nu', "Poisson's ratio", r'\\nu'),
 e('\\tau_{ss}', 'solid-solution strengthening contribution', SUB('\\\\tau', 'ss')),
 e('C', 'solute concentration', L('C')),
 e('T', 'line tension of the dislocation \\(\\approx\\alpha Gb^2\\)', L('T', '_^')),
 e('R', 'radius of curvature of the bowed dislocation', L('R', '_') + '|' + SUB('R', '\\\\?min')),
 e('\\alpha', 'half-angle the bowed segment turns through', r'\\alpha', ('s7',)),
 e('\\alpha', 'half-angle the bowed segment turns through', r'\\sin\\alpha|-\\alpha'),
 e('\\alpha', 'numerical constant (≈0.5)', r'\\alpha', tuple('s%d' % i for i in range(14) if i != 7) + ('summary', 'mistakes', 'find-mistake', 'taster')),
 e('\\alpha', 'numerical constant (≈0.5)', r'\\alpha\s*\\?,?\s*G|\\alpha\s*=\s*0|\\alpha\s*\\approx'),
 e('\\theta', 'angle along the bowed arc', r'\\theta', ('s7',)),
 e('\\theta', 'angle', r'\\theta', Not('s7')),
 e('L', 'length of the pinned dislocation segment (= spacing between obstacles)', L('L', '_')),
 e('\\tau_o,\\ \\tau_p', 'Orowan (bowing) stress to pass particles \\(\\approx2T/bL\\)', r'\\tau_\{?[op]\b|\\tau_\{?\\?(max|min)'),
 e('F_V,\\ F_W', 'volume and weight fraction of particles', SUB('F', '[VW]')),
 e('d', 'particle diameter', L('d', '\\\\'), ('s8',)),
 e('d', 'particle diameter', r'\{d\}\{\\sqrt|d\s*/\s*\\sqrt|=\\frac\{d\}'),
 e('d', 'average grain diameter', L('d', '\\\\') + '|' + r'd\^\{?-', ('s0', 's4', 's12', 'summary', 'mistakes', 'find-mistake', 'taster')),
 e('d', 'average grain diameter', r'd\^\{?-|k_y\s*d'),
 e('A_0,\\ A_d', 'cross-section before and after cold work', r'A_\{?[0d]'),
 e('d_0,\\ d_d', 'diameter before and after drawing', r'd_\{?[0d]'),
 e('\\tau_{FR}', 'stress to operate a Frank-Read source \\(=2T/bL\\)', SUB('\\\\tau', 'FR')),
 e('\\rho', 'dislocation density (line length per volume)', r'\\rho'),
 e('\\tau_{wh},\\ \\tau_D', 'work-hardening contribution \\(\\sim\\sqrt\\rho\\)', r'\\tau_\{?(wh|D)'),
 sy,
 e('\\sigma_{GB}', 'grain-boundary (Hall-Petch) contribution \\(=k_yd^{-1/2}\\)', SUB('\\\\sigma', 'GB')),
 e('\\sigma_0', 'friction stress (strength of a very large grain)', SUB('\\\\sigma', '0')),
 e('k_y', 'Hall-Petch coefficient (grain-boundary locking parameter)', SUB('k', 'y')),
 e('k', 'solid-solution strengthening constant', L('k', '_'), ('s6',)),
 e('n', 'number of dislocations piled up at a grain boundary', L('n'), ('s12',)),
 Tm, e('T_R', 'recrystallisation temperature', SUB('T', 'R')),
 e('\\delta R,\\ \\delta l', 'small change in radius / length', r'\\delta'),
 F_, e('A,\\ A_S', 'cross-section and slip-plane area', L('A', '_') + '|' + SUB('A', 'S')),
 DELTA,
]

B5 = [
 e('\\alpha,\\ \\gamma,\\ \\mathrm{Fe_3C}', 'ferrite (BCC), austenite (FCC), cementite', r'\\alpha|\\gamma|Fe_3C|Fe_\{?3'),
 e('L', 'liquid', L('L', '(')),
 C0, W_frac,
 e('W_p', 'fraction of pearlite', SUB('W', 'p')),
 e("W_{\\alpha'},\\ W_{\\mathrm{Fe_3C}'}", 'fraction of proeutectoid ferrite / cementite', r"W_\{\\alpha'|W_\{\\mathrm\{Fe_3C\}'|W_\{\\alpha\s*e"),
 e('y', 'fraction transformed (0 to 1)', L('y') + '|' + SUB('y', '[12]')),
 e('k', 'Avrami rate constant (depends on temperature)', L('k')),
 e('n', 'Avrami exponent (typically 1-4)', L('n')),
 e('t', 'time', L('t') + '|' + SUB('t', '[12]')),
 e('t_{0.5}', 'time for 50 % transformation; rate \\(=1/t_{0.5}\\)', r't_\{?0\.'),
 e('\\Delta T', 'undercooling below the eutectoid temperature', r'\\Delta\s*T'),
 e('T_E', 'eutectoid temperature (727 °C)', SUB('T', 'E')),
 e('E_\\alpha,\\ V_\\alpha', "Young's modulus and volume fraction of each phase (rule of mixtures)", r'[EV]_\{?\\(alpha|beta)|E_\{\\text'),
 e('H', 'hardness', L('H')),
 e('a,\\ c', 'lattice parameters of the BCT martensite cell', L('a') + '|' + L('c'), ('s8',)),
 e('C_i', 'content of alloying element \\(i\\) (wt%)', SUB('C', 'i')),
 e('C', 'carbon content (wt%)', L('C'), ('s8',)),
 DELTA,
]

B6 = [
 e('\\sigma', 'applied (remote) stress', r'\\sigma(?![_A-Za-z])'),
 e('\\sigma_0', 'nominal stress far from the crack', SUB('\\\\sigma', '0'), ('s2', 'summary')),
 e('\\sigma_m', 'maximum stress at the crack tip', SUB('\\\\sigma', 'm\\b'), ('s0', 's2')),
 e('\\sigma_m', 'mean stress of the cycle \\(=(\\sigma_{max}+\\sigma_{min})/2\\)', SUB('\\\\sigma', 'm\\b'), Not('s0', 's2')),
 e('\\sigma_m\\approx2\\sigma_0\\sqrt{a/\\rho}', 'crack-tip stress for a crack of length \\(a\\) and tip radius \\(\\rho\\)', r'2\\sigma_0', ('summary',)),
 e('\\rho', 'radius of curvature of the crack tip', r'\\rho'),
 e('K_t', 'stress concentration factor \\(=\\sigma_m/\\sigma_0\\)', SUB('K', 't')),
 e('a', 'crack length (surface crack) or half-length (internal crack)', L('a', '_') + r'|a_\{?[012c]'),
 e('a_c', 'critical crack length for fracture', SUB('a', 'c')),
 e('a_0', 'initial crack length', SUB('a', '0')),
 e('\\gamma_s,\\ \\gamma_p', 'surface energy and plastic work per unit area of crack', r'\\gamma_\{?[sp]'),
 E_Y,
 e('U,\\ U_s,\\ U_e', 'energy: surface energy gained, elastic energy released', L('U') + '|' + SUB('U', '[se]')),
 e('\\sigma_f,\\ \\sigma_c', 'fracture stress (critical stress)', r"\\sigma_\{?[fc]\b(?!')"),
 e('K', 'stress intensity factor \\(=Y\\sigma\\sqrt{\\pi a}\\)', L('K', '_') + '|' + SUB('K', '(max|2)'), tuple('s%d' % i for i in range(13)) + ('summary', 'mistakes', 'find-mistake', 'taster')),
 e('K', 'stress intensity factor \\(=Y\\sigma\\sqrt{\\pi a}\\)', r'K\s*=\s*Y|K\s*\\ge|K\s*\\geq|\\Delta\s*K|K_\{?max'),
 e('K_{Ic}', 'plane-strain fracture toughness', SUB('K', 'Ic')),
 e('Y', 'geometry factor (≈1)', L('Y')),
 e('E^*,\\ E_{max},\\ E_{min}', 'impact energy: upper shelf, lower shelf and their midpoint', r'E\^\*|E_\{?(max|min|[12])'),
 e('T,\\ T^*', 'temperature; \\(T^*\\) = ductile-brittle transition temperature', L('T', '_')),
 T1T2,
 e('h_0,\\ h', 'pendulum height before and after the impact', r'h_\{?0|' + L('h')),
 e('\\sigma_{max},\\ \\sigma_{min}', 'highest and lowest stress in the cycle', r'\\sigma_\{?(max|min)'),
 e('\\sigma_a', 'stress amplitude \\(=(\\sigma_{max}-\\sigma_{min})/2\\)', SUB('\\\\sigma', 'a')),
 e('\\sigma_r,\\ \\Delta\\sigma', 'stress range \\(=\\sigma_{max}-\\sigma_{min}\\)', SUB('\\\\sigma', 'r') + r'|\\Delta\s*\\sigma'),
 e('R', 'stress ratio \\(=\\sigma_{min}/\\sigma_{max}\\)', L('R'), tuple('s%d' % i for i in range(13)) + ('summary', 'mistakes', 'find-mistake', 'taster')),
 e('R', 'stress ratio \\(=\\sigma_{min}/\\sigma_{max}\\)', r'R\s*=\s*\\?f?r?a?c?\{?\\sigma_\{?min'),
 e('S,\\ N', 'stress amplitude and cycles (S-N curve)', L('S', '_') + '|' + L('N', '_') + r'|[SN]_\{?[12]'),
 e('\\sigma_e,\\ \\sigma_u', 'fatigue (endurance) limit and tensile strength (Goodman)', r'\\sigma_\{?[eu]\b'),
 e('N_f', 'cycles to failure', SUB('N', 'f')),
 e("\\sigma_f',\\ b", 'Basquin fatigue strength coefficient and exponent', r"\\sigma_f'|\\sigma_\{f\}'|" + L('b')),
 e("\\varepsilon_f',\\ c", 'Coffin-Manson ductility coefficient and exponent', r'\\varepsilon_\{?f|' + L('c')),
 e('\\Delta\\varepsilon_p', 'plastic strain range', SUB('\\\\varepsilon', 'p')),
 e('\\alpha,\\ \\beta,\\ C_1,\\ C_2', 'constants in the alternative Basquin / Coffin-Manson forms', r'\\alpha|\\beta|C_\{?[12]'),
 e('da/dN', 'crack growth per cycle', r'da\s*/\s*dN|\\frac\{da\}\{dN\}'),
 e('A,\\ m', 'Paris-law constants: \\(da/dN=A(\\Delta K)^m\\)', L('A') + '|' + L('m'), ('s10', 'summary')),
 e('A,\\ m', 'Paris-law constants: \\(da/dN=A(\\Delta K)^m\\)', r'A\s*\\?l?e?f?t?\(\\Delta\s*K|A\s*\(Y'),
 e('A', 'cross-sectional area', L('A'), ('s8', 'taster')),
 e('F,\\ d', 'load and bar diameter', L('F', '_') + '|' + L('d', '\\\\'), ('s8', 'taster')),
 e('\\Delta K,\\ K_{max}', 'stress-intensity range and peak in a cycle', r'\\Delta\s*K|K_\{?max'),
 e('\\Delta K_{th}', 'threshold below which a crack does not grow', SUB('K', 'th')),
 e('\\dot\\varepsilon_s', 'steady-state (secondary) creep rate', r'\\dot\s*\{?\\varepsilon'),
 e('K,\\ K_1,\\ K_2', 'creep material constants', L('K', '_') + '|' + SUB('K', '[12]'), ('s13',)),
 e('K,\\ K_1,\\ K_2', 'creep material constants', r'K_?\{?[12]?\}?\s*\\?,?\s*\\sigma\^'),
 e('n', 'stress exponent of creep', L('n')),
 e('Q_c,\\ Q', 'activation energy for creep', SUB('Q', 'c') + '|' + L('Q')),
 e('R', 'gas constant \\(=8.314\\ \\mathrm{J\\,mol^{-1}K^{-1}}\\)', L('R'), ('s13',)),
 e('R', 'gas constant \\(=8.314\\ \\mathrm{J\\,mol^{-1}K^{-1}}\\)', r'Q_\{?c\}?\s*/\s*R|\{R\}|/RT|\{RT'),
 Tm,
 e('t_r', 'rupture lifetime', SUB('t', 'r')),
 e('\\sigma_y', 'yield strength', SUB('\\\\sigma', 'y')),
 DELTA,
]

C1 = [
 e('n', 'degree of polymerisation: repeat units per chain', L('n'), ('s2', 's3', 's4', 's5', 's7', 's8', 's9', 'summary', 'mistakes', 'find-mistake', 'taster')),
 e('n', 'degree of polymerisation: repeat units per chain', r'\}_n|\)_n|_\{?n\}?\\text'),
 e('n', 'number of repeat units per unit cell \\(=\\rho V_CN_A/A\\)', L('n'), ('s6',)),
 e('n', 'number of repeat units per unit cell \\(=\\rho V_CN_A/A\\)', r'n\s*=\s*\\rho'),
 e('m', 'molar mass of one repeat unit', L('m')),
 e('DP', 'degree of polymerisation \\(=\\bar M_n/m\\)', r'\bDP\b', None, 't'),
 e('\\bar M_n', 'number-average molecular weight', SUB('M', 'n')),
 e('\\bar M_w', 'weight-average molecular weight', SUB('M', 'w')),
 e('M_i', 'mean molecular weight of size class \\(i\\)', '(?:' + SUB('M', 'i') + ')'),
 e('x_i,\\ N_i', 'number fraction and number of chains in class \\(i\\)', r'[xN]_\{?i'),
 e('w_i,\\ m_i', 'weight fraction and mass of chains in class \\(i\\)', r'[wm]_\{?i'),
 e('\\rho_c,\\ \\rho_a,\\ \\rho_s', 'density of fully crystalline, fully amorphous, and the sample', r'\\rho_\{?[cas]'),
 e('f', 'crystalline (volume) fraction', L('f')),
 e('a,\\ b,\\ c', 'unit-cell edge lengths', L('a') + '|' + L('b') + '|' + L('c'), ('s6',)),
 e('\\alpha,\\ \\beta,\\ \\gamma', 'unit-cell angles', r'\\alpha|\\beta|\\gamma', ('s6',)),
 e('V,\\ V_C', 'unit-cell volume', L('V', '^') + '|' + SUB('V', 'C')),
 e('A', 'molar mass of the repeat unit', L('A', '_'), ('s6',)),
 e('A', 'molar mass of the repeat unit', r'(?:N_A\s*/\s*A)'),
 NA, e('\\rho', 'density', r'\\rho(?![_A-Za-z])'),
 sig_, eps_,
 e('\\sigma_t,\\ \\sigma_n', 'true stress and nominal (engineering) stress', SUB('\\\\sigma', '[tn]')),
 e('e', 'engineering strain (\\(e=-1\\) is zero length)', r'\(1\s*\+\s*e\)|' + L('e', '^') + r'(?=\s*(=|\\approx))', ('s11',)),
 e('e', 'engineering strain (\\(e=-1\\) is zero length)', r'\(1\s*\+\s*e\)'),
 e('A,\\ A_0', 'current and original cross-section', L('A', '_') + '|' + SUB('A', '0'), ('s10', 's11', 'summary')),
 F_, e('l,\\ l_0', 'length and original length', L('l') + '|' + SUB('l', '0')),
 E_Y, sy,
 e('\\sigma_{TS}', 'tensile strength', SUB('\\\\sigma', 'TS')),
 e('T_g', 'glass transition temperature', SUB('T', 'g')),
 Tm, e('T', 'temperature', L('T', '_') + '|' + SUB('T', '[1-7]')),
 e('E_r(t)', 'relaxation modulus: stress at time \\(t\\) ÷ the fixed strain', SUB('E', 'r')),
 e('\\varepsilon_0', 'the fixed strain held in the relaxation test', SUB('\\\\varepsilon', '0'), Not('s19')),
 e('\\dot\\varepsilon_0', 'reference strain rate (a constant, Eyring)', r'\\dot\s*\{?\\varepsilon\}?_\{?0', ('s19',)),
 e('\\sigma_0,\\ \\sigma(0)', 'initial stress', SUB('\\\\sigma', '0') + r'|\\sigma\(0'),
 e('t', 'time', L('t') + '|' + SUB('t', '[0-9ri]')),
 e('\\tau', 'relaxation time: stress falls to \\(1/e\\) (37 %)', r'\\tau'),
 e('\\eta', 'viscosity of the dashpot (Pa s)', r'\\eta'),
 e('E_1,\\ E_2', 'spring moduli', SUB('E', '[12]')),
 e('\\varepsilon_s,\\ \\varepsilon_d', 'strain in the spring and in the dashpot', SUB('\\\\varepsilon', '[sd]')),
 e('\\dot\\varepsilon', 'strain rate', r'\\dot(?!s)'),
 e('J(t)', 'creep compliance: strain per unit stress after time \\(t\\)', L('J')),
 e('\\Delta\\sigma_i,\\ t_i', 'stress step \\(i\\) and the time it is applied', SUB('\\\\sigma', 'i') + '|' + SUB('t', 'i')),
 e('\\Delta H,\\ V^*', 'activation energy and activation volume (Eyring)', r'\\Delta\s*H(?!_)|V\^\*|V\^\{\*'),
 k_B,
 e('[\\eta],\\ K,\\ a', 'intrinsic viscosity and Mark-Houwink constants \\([\\eta]=KM^a\\)', r'\[\\eta\]|KM\^a'),
 DELTA,
]

C2 = [
 e('E', "Young's modulus (stiffness)", L('E', '_')),
 e('E_\\parallel,\\ E_\\perp', 'modulus along and across the fibres', r'E_\{?\\(parallel|perp)'),
 e('\\alpha_\\parallel,\\ \\alpha_\\perp', 'swelling (or thermal expansion) along and across the fibres', r'\\alpha'),
 e('E_{cl}', 'longitudinal modulus of the composite (iso-strain) \\(=E_mV_m+E_fV_f\\)', SUB('E', 'cl')),
 e('E_{ct}', 'transverse modulus (iso-stress) \\(1/E_{ct}=V_m/E_m+V_f/E_f\\)', SUB('E', 'ct')),
 e('E_m,\\ E_f', 'modulus of the matrix and of the fibre', r'E_\{?[mf]\b'),
 e('V_m,\\ V_f', 'volume fraction of matrix and fibre', r'V_\{?[mf]\b'),
 e('\\sigma_c,\\ \\sigma_m,\\ \\sigma_f', 'stress in the composite, matrix and fibre', r'\\sigma_\{?[cmf]\b'),
 e('\\sigma^*_{cl},\\ \\sigma^*_f', 'longitudinal tensile strength of the composite; fibre strength', r'\\sigma\^\*|\\sigma\'_'),
 e('\\varepsilon_c,\\ \\varepsilon_m,\\ \\varepsilon_f', 'strain in composite, matrix and fibre', r'\\varepsilon_\{?[cmf]\b'),
 e('\\varepsilon_f^*', 'fibre failure strain', r'\\varepsilon_\{f\}\^'),
 e('\\varepsilon_{ym}', 'matrix yield strain', SUB('\\\\varepsilon', 'ym')),
 e('F_c,\\ F_m,\\ F_f', 'load on composite, matrix and fibres', r'F_\{?[cmf]\b'),
 e('A_c,\\ A_m,\\ A_f', 'cross-section areas', r'A_\{?[cmf]\b'),
 e('\\rho', 'density', r'\\rho'),
 e('\\sigma_{TS}', 'tensile strength', SUB('\\\\sigma', 'TS')),
 e('E_{11},\\ E_{22},\\ G_{12},\\ \\nu_{12}', 'ply moduli along and across the fibres, in-plane shear modulus, Poisson ratio', r'E_\{?(11|22)|G_\{?12|\\nu_\{?12'),
 e('E(\\theta)', 'in-plane stiffness when loaded at angle \\(\\theta\\) to the fibres', r'\\theta'),
 e('E_{0/90},\\ E_{quasi}', 'stiffness of a cross-ply and of a quasi-isotropic laminate', r'E_\{0/90|E_\{\\text\{quasi'),
 e('I', 'second moment of area of the panel section', L('I')),
 e('t,\\ d', 'face-sheet thickness and distance between the faces', L('t') + '|' + L('d'), ('s11',)),
 e('t,\\ d', 'face-sheet thickness and distance between the faces', r'\\tfrac12\s*td'),
 eps_, sig_,
]

C3 = [
 e('t', 'slice (layer) thickness', L('t'), ('s14', 'summary', 'mistakes', 'find-mistake', 'taster')),
 e('t', 'slice (layer) thickness', r't\\cos'),
 e('\\delta', 'staircase error: largest gap between the steps and the true surface \\(=t\\cos\\theta\\)', r'\\delta'),
 e('\\theta', 'angle of the surface from horizontal', r'\\theta'),
 e('x,\\ y', 'horizontal and vertical step sizes', L('x') + '|' + L('y'), ('s14',)),
 e('x,\\ y', 'beam deflection directions', L('x') + '|' + L('y'), ('s12',)),
 Tm, e('T_{rx}', 'recrystallisation temperature', SUB('T', 'rx')),
 e('m', 'mass deposited', L('m')),
 e('I', 'current (A)', L('I')),
 e('t', 'time', L('t'), ('s7',)),
 e('t', 'time', r'I\s*\\?,?\s*t\b|It\b'),
 e('M', 'molar mass of the metal', L('M')),
 e('n', 'electrons per ion deposited', L('n'), ('s7',)),
 e('n', 'electrons per ion deposited', r'n\s*\\?,?\s*F'),
 e('F', "Faraday's constant \\(=96\\,485\\ \\mathrm{C/mol}\\)", L('F')),
 e('Q', 'charge passed \\(=It\\)', L('Q')),
 e('A,\\ \\rho', 'plated area and density of the coating', L('A') + '|' + r'\\rho', ('s7',)),
 e('A', 'area of one slice', L('A'), ('s12',)),
 e('v,\\ d', 'beam scan speed and spot width', L('v') + '|' + L('d'), ('s12',)),
 e('t,\\ A,\\ v,\\ d', 'time per slice ≈ slice area ÷ (scan speed × spot width)', r'A\s*/\s*\(vd\)'),
 e('v', 'rim (surface) speed \\(=\\pi DN\\)', L('v'), ('s5',)),
 e('D,\\ N', 'wheel diameter and revolutions per second', L('D') + '|' + L('N'), ('s5',)),
 e('N', 'number of parts made', L('N'), Not('s5')),
 e('C', 'cost', r'C_\{\\text'),
 e('h\\nu', 'energy of one photon (\\(h\\) Planck, \\(\\nu\\) frequency)', r'h\s*\\nu'),
 e('E', 'photon energy \\(=hc/\\lambda\\)', L('E', '_') + '|' + r'E_\{?\d'),
 lam_w, c_l,
 e('k_i,\\ k_p', 'rate constants of inhibition (by O₂) and of propagation', r'k_\{?[ip]'),
 e('k', 'rate constant', L('k')),
]

C4 = [
 e('\\mathrm M,\\ n', 'a metal and the number of electrons it loses', L('M') + '|' + L('n'), ('s3', 'summary', 'mistakes')),
 e('e^-', 'electron', r'(?:e\^-|e\^\{-)'),
 e('E_a', 'activation energy', SUB('E', 'a')),
 e('R', 'gas constant', L('R'), ('s2',)),
 e('R', 'electrical resistivity', L('R'), ('s13',)),
 e('T', 'temperature', L('T'), ('s2',)),
 e('V^\\circ,\\ \\Delta V^\\circ', 'standard electrode potential; cell voltage \\(=V^\\circ_{cathode}-V^\\circ_{anode}\\)', r'V\^'),
 e('\\sigma_{max},\\ \\sigma_{min},\\ \\sigma_m', 'highest, lowest and mean stress of the cycle', r'\\sigma_\{?(max|min|m\b)'),
 e('S', 'stress amplitude (half the swing)', L('S'), ('s1', 'summary')),
 e('E', 'photon energy \\(=hc/\\lambda\\)', L('E'), ('s9', 'summary')),
 e('E', "Young's modulus", L('E'), ('s11', 's12', 's13')),
 e('E', "Young's modulus", r'FL/\(AE|E\s*=\s*\d|\{E\s*\\?,?\s*H'),
 e('E', 'photon energy \\(=hc/\\lambda\\)', r'E\s*=\s*\\?d?f?r?a?c?\{?hc'),
 h_P, c_l,
 e('\\lambda', 'wavelength', r'\\lambda', ('s9', 'summary')),
 e('\\lambda', 'thermal conductivity (W/m K)', r'\\lambda', Not('s9')),
 e('m', 'mass of the component \\(=AL\\rho\\)', L('m')),
 e('F,\\ L', 'load carried and length of the tie', L('F') + '|' + L('L')),
 e('A', 'cross-section (the free variable)', L('A')),
 e('\\rho', 'density', r'\\rho'),
 sy,
 e('M', 'material index: the combination to maximise (e.g. \\(\\sigma_y/\\rho\\))', L('M'), ('s11', 's12', 's13', 'summary')),
 e('M', 'material index: the combination to maximise (e.g. \\(\\sigma_y/\\rho\\))', r'M\s*=\s*\\'),
 e('n', 'exponent in the index (sets the slope of the line)', r'\^\{?\\,?n\}', Not('s3')),
 e('\\mathrm M,\\ n', 'a metal and the number of electrons it loses', r'M\^\{n\+'),
 e('C', 'constant along an index line', L('C')),
 e('C_m', 'cost per kg', SUB('C', 'm')),
 e('\\delta', 'extension', r'\\delta'),
 e('Q', 'thermal effusivity \\(=\\sqrt{\\rho\\lambda C_p}\\): how fast a surface drains heat from skin', L('Q') + '|' + SUB('Q', '[12]')),
 e('C_p', 'specific heat capacity', SUB('C', 'p')),
 e('T_1,\\ T_2,\\ T_c', 'temperatures of the two bodies and of the contact', SUB('T', '[12c]')),
 e('H', 'hardness', L('H'), ('s13',)),
 e('S', 'soft/hard index \\(=\\sqrt{EH}\\): low feels soft, high feels hard', L('S'), ('s13',)),
 DELTA,
]

C5 = [
 e('E', 'energy of one photon \\(=h\\nu=hc/\\lambda\\)', L('E', '_^'), Not('s17')),
 e('E,\\ E^0', 'cell potential (voltage); \\(E^0\\) under standard conditions', r'E\^0|E\^\{0', None),
 e('E,\\ E^0', 'cell potential (voltage); \\(E^0\\) under standard conditions', L('E', '_^'), ('s17',)),
 e('\\vec E,\\ \\vec B', 'electric and magnetic fields of the light wave', r'\\vec'),
 h_P, nu_f, lam_w, c_l,
 e('\\lambda_{max}', 'longest wavelength the cell can absorb \\(=hc/E_g\\)', r'\\lambda_\{?(max|edge)'),
 e('E_g', 'band gap', SUB('E', 'g')),
 e('S', 'solar constant: sunlight power per m² at Earth', L('S'), ('s9',)),
 e('P_{sun},\\ P_{Earth}', 'power emitted by the Sun / intercepted by Earth', r'P_\{?(sun|Earth)'),
 e('d,\\ R_E', 'Sun-Earth distance and Earth radius', L('d') + '|' + SUB('R', 'E'), ('s9',)),
 e('P_{ads},\\ P_{des}', 'pressure during adsorption and desorption', r'P_\{?(ads|des)'),
 e('x', 'fraction of lithium moved', L('x'), ('s18', 's19', 's20', 's21', 's22', 'summary', 'taster')),
 e('x', 'position along the wave', L('x'), ('s8',)),
 e('I,\\ V', 'cell current and voltage', L('I') + '|' + L('V')),
 e('P', 'power \\(=VI\\)', L('P')),
 e('I_0,\\ V_T', 'diode saturation current and thermal voltage \\(k_BT/e\\)', r'I_\{?0|V_\{?T'),
 e('I_L', 'light-generated current', SUB('I', 'L')),
 e('I_{sc},\\ V_{oc}', 'short-circuit current and open-circuit voltage', r'I_\{?sc|V_\{?oc'),
 e('I_{mp},\\ V_{mp},\\ P_{max}', 'current, voltage and power at the maximum-power point', r'[IV]_\{?mp|P_\{?max'),
 e('FF', 'fill factor \\(=P_{max}/(V_{oc}I_{sc})\\)', r'\bFF\b', None, 't'),
 e('\\eta', 'efficiency \\(=P_{max}/P_{in}\\)', r'\\eta'),
 e('P_{in}', 'power of the light falling on the cell', SUB('P', 'in')),
 e('\\varphi_B', 'built-in potential of the junction', r'\\varphi'),
 e('\\Delta G', 'Gibbs free energy change \\(=-nFE\\)', r'\\Delta\s*G'),
 e('n', 'electrons transferred per formula unit', L('n'), ('s17', 's19', 's20', 'summary', 'taster')),
 e('F', "Faraday's constant \\(=96\\,485\\ \\mathrm{C/mol}\\)", L('F')),
 e('Q', 'reaction quotient (Nernst equation)', L('Q'), ('s17',)),
 e('Q', 'specific capacity \\(=nF/(3.6M)\\) mAh/g', L('Q') + '|' + r'Q_\{?(th|practical|theory)', Not('s17')),
 e('M', 'molar mass of the electrode material', L('M')),
 e('R,\\ T', 'gas constant and temperature', L('R') + '|' + L('T'), ('s17',)),
 e('k', 'C-rate multiple (\\(k\\)C)', L('k')),
 e('m_i,\\ \\mathrm{GWP}_i', 'mass of gas \\(i\\) and its global warming potential', r'm_\{?i|GWP'),
 e('m', 'mass', L('m')),
]

PREV = [
 # B3: free-energy curves
 G_gibbs, H_ent, T_K,
 e('\\Delta G_{mix},\\ \\Delta H_{mix},\\ \\Delta S_{mix}', 'free energy, enthalpy and entropy of mixing', r'[GHS]_\{?mix'),
 e('G_A,\\ G_B', 'free energies of pure A and pure B', SUB('G', '[AB]')),
 e('x', 'mole fraction of B', L('x')),
 e('\\Omega', 'interaction parameter', r'\\Omega'),
 R_gas, T1T2,
 C0, C_comp, W_frac,
 e('C_1,\\ C_2,\\ C_3', 'compositions marked on the free-energy curve', SUB('C', '[123]')),
 # C1: viscoelasticity, Eyring, MW
 e('\\sigma', 'stress', r'\\sigma(?![_A-Za-z])'),
 e('\\varepsilon', 'strain', r'\\varepsilon(?![_A-Za-z])'),
 e('\\dot\\varepsilon', 'strain rate', r'\\dot(?!s)'),
 e('E,\\ E_1,\\ E_2', 'spring modulus', L('E', '^') + '|' + SUB('E', '[12]')),
 e('\\eta', 'dashpot viscosity (Pa s)', r'\\eta(?!\])'),
 e('\\tau', 'relaxation time \\(=\\eta/E\\): stress falls to 37 %', r'\\tau'),
 e('t,\\ t_r', 'time; \\(t_r\\) = when the load is removed', L('t') + '|' + SUB('t', 'r')),
 e('\\sigma_0', 'initial stress', r'\\sigma_\{?0'),
 e('\\varepsilon_0', 'the fixed strain held in the relaxation test', r'(?<!\\dot)(?<!\\dot\{)\\varepsilon\}?_\{?0'),
 e('\\dot\\varepsilon_0', 'reference strain rate (a constant, Eyring)', r'\\dot\s*\{?\\varepsilon\}?_\{?0'),
 e('\\varepsilon_s,\\ \\varepsilon_d', 'strain in the spring and in the dashpot', SUB('\\\\varepsilon', '[sd]')),
 e('\\sigma_i,\\ \\varepsilon_i', 'stress and strain at step (or point) 1, 2, 3', r'\\(sigma|varepsilon)_\{?[123]'),
 e('k_i,\\ t_i', 'load step \\(i\\) (as a multiple of the test load) and when it is applied', r'k_\{?i|t_\{?i'),
 e('c(t),\\ J(t)', 'creep strain (compliance) after time \\(t\\) under the test load', r'c\(t|J\(t|' + L('J')),
 e('\\Delta H,\\ V^*', 'activation energy and activation volume (Eyring)', r'\\Delta\s*H(?!_)|V\^\*|V\^\{\*'),
 e('k', "Boltzmann's constant \\(=1.38\\times10^{-23}\\ \\mathrm{J/K}\\)", r'kT|k\s*=\s*1\.38'),
 sy,
 e('\\bar M_n,\\ \\bar M_w', 'number- and weight-average molecular weight', r'M_\{?[nw]'),
 e('[\\eta],\\ K,\\ a', 'intrinsic viscosity and Mark-Houwink constants', r'\[\\eta\]|KM\^a'),
 DELTA,
]

GX = {  # guide-only extras (guides ignore section lists)
 'C5': [e('x', 'fraction of lithium moved', L('x')), e('n', 'number of moles / electrons transferred', L('n'))],
}

D = {'A1': A1, 'A2': A2, 'A3': A3, 'B1': B1, 'B2': B2, 'B3': B3, 'B4': B4, 'B5': B5, 'B6': B6,
     'C1': C1, 'C2': C2, 'C3': C3, 'C4': C4, 'C5': C5, 'PREV': PREV}

# guides: section filters do not apply there, so keep only entries without a fixed section list
for _k in list(D):
    D[_k + 'g'] = [x for x in D[_k] if len(x) < 5 or isinstance(x[4], Not)] + GX.get(_k, [])
D['PREV'] = D['PREVg']

# ===== 17 Dec 2026: every symbol on screen defined (audit.py) =====
_orb = S('s,\\ p,\\ d,\\ f', 'subshell (orbital type) labels: \\(2p\\) = the p subshell of shell 2', 's | p | d | f')
_pxyz = S('p_x,\\ p_y,\\ p_z', 'the three p orbitals, pointing along the \\(x\\), \\(y\\), \\(z\\) axes', 'p_x | p_y | p_z')
_hkl = S('(hkl),\\ [uvw]', 'Miller indices of a plane / of a direction (whole numbers)', 'h | k | l | u | v | w')
D['A1'] += [_orb, _pxyz,
 S('\\Psi,\\ \\mathbf r,\\ t', 'wave function of the electron, position, time', '\\mathbf r | t'),
 S('P', 'probability'), S('x,\\ y,\\ z', 'axes', 'x | y | z'),
 S('E_{cell},\\ E^\\circ_{reduced},\\ E^\\circ_{oxidised}', 'cell voltage; standard potential of the half-reaction being reduced / oxidised', 'E_{cell} | E_{reduced} | E_{oxidised}'),
 S('f_i,\\ m_i,\\ i', 'fraction and mass of isotope \\(i\\)', 'i'),
 S('\\mathcal R', 'Rydberg constant', 'R'), S('w', 'atomic weight (amu)')]
D['A1g'] += [_orb, S('n', 'shell number / number of moles'), S('E_{cell},\\ E^\\circ', 'cell voltage; standard electrode potentials', 'E_{cell} | E_{reduced} | E_{oxidised}'), S('f_i,\\ m_i', 'fraction and mass of isotope \\(i\\)', 'i')]
D['A2'] += [_orb, _pxyz,
 S('\\sigma,\\ \\sigma^*,\\ \\pi,\\ \\pi^*', 'bonding and antibonding molecular orbitals', '\\sigma'),
 S('KK', 'shorthand for the two filled inner (K-shell) orbitals', 'K'),
 S('U(r),\\ U_0', 'bond energy at separation \\(r\\); depth of the energy well', 'U_0'),
 S('F', 'force between the two atoms \\(=\\mathrm dU/\\mathrm dr\\)', 'f'),
 S('k', 'any power (in the differentiation rule)'), S('L', 'length of a line of atoms'),
 S('r_{F\\max}', 'separation where the attractive force is largest', 'r_{Fmax}'),
 S('n', 'highest occupied shell'), S('i,\\ t,\\ y', 'integration limits / dummy letters', 'i | t | y')]
D['A2g'] += [S('\\sigma', 'stress \\(=F/r_0^2\\)'), S('L', 'length of a line of atoms'), S('r_{F\\max}', 'separation where the attractive force is largest', 'r_{Fmax}')]
D['A3'] += [_hkl,
 S('a_{FCC},\\ a_{BCC}', 'lattice parameter (cube edge) of the FCC / BCC cell', 'a_{FCC} | a_{BCC}'),
 S('R_{Fe}', 'atomic radius of iron'), S('E,\\ E_{poly\\ iron}', 'Young\'s modulus (of polycrystalline iron)', 'E | E_{poly iron}'),
 S('n', 'order of the reflection (whole number) / atoms per cell'),
 S('N_{atoms},\\ V_{atom},\\ V_{unit\\ cell}', 'atoms per cell, volume of one atom, cell volume', 'N_{atoms} | V_{atom} | V_{unit cell} | V_{cell}'),
 S('P,\\ P_x,\\ P_y,\\ P_z', 'a point in the cell and its coordinates', 'P | P_x | P_y | P_z'),
 S('q,\\ r,\\ s', 'point indices: fractions of \\(a\\), \\(b\\), \\(c\\)', 'r'),
 S("u',\\ v',\\ w'", 'three-index direction (converted to four-index \\([uvtw]\\))', "v'"),
 S('b', 'lattice parameter along the second axis'), S('S,\\ Q,\\ T', 'points on the two X-ray paths', 'S | Q | T')]
D['A3g'] += [_hkl, S('a_{FCC},\\ a_{BCC},\\ a_{HCP},\\ c_{HCP}', 'lattice parameters of the FCC, BCC, HCP cells', 'a_{FCC} | a_{BCC} | a_{HCP} | c_{HCP} | a_{austenite}'),
 S('n', 'atoms per unit cell'), S('r', 'atomic radius'), S('b', 'lattice parameter along the second axis')]
D['A1'] += [S('r', 'distance from the nucleus')]
D['B1'] += [_hkl,
 S('\\mathbf d_0,\\ \\mathbf e', 'unit vectors in the slip plane: the steepest line, and the horizontal', '\\mathbf d_0 | \\mathbf e'),
 S('\\mathbf n_s', 'unit normal to the slip plane'),
 S('\\varepsilon_1,\\ \\varepsilon_2', 'two strains on the straight (elastic) part of the curve', '\\varepsilon_1 | \\varepsilon_2'),
 S('A,\\ n', 'constant and power of the repulsive term \\(A/r^n\\)', 'A', n=['s3'], g=None), S('A', 'cross-sectional area of the rod', n=['s6'], g=None),
 S('A_1', 'atomic weight of component 1 (g/mol)'),
 S('F_t', 'tensile (normal) force on the surface'), S('F_{max}', 'largest bond force'),
 S('m', 'Schmid factor \\(\\cos\\phi\\cos\\lambda\\)'), S('N', 'bonds crossing a unit area of the plane'),
 S('r', 'distance between two atoms'), S('U', 'bond energy'), S('y', 'height of the block'), S('z', 'load axis')]
D['B1g'] += [S('\\phi_{old}', 'angle in the older notation'), S('A', 'cross-sectional area of the rod'), S('(hkl)[uvw]', 'a slip plane and slip direction', 'r'),
             S('\\mu m', 'micrometre', '\\mu')]
D['B2'] += [S('G_{solid},\\ G_{liquid}', 'free energy per volume of the solid / liquid', 'G_{solid} | G_{liquid}'),
 S('\\Delta G^*_{hom},\\ \\Delta G^*_{het}', 'barrier height for nucleating in the bulk liquid / on a surface', '\\Delta G_{hom} | \\Delta G_{het}'),
 S('H,\\ E,\\ P,\\ V', 'enthalpy = internal energy + pressure × volume', 'P'),
 S('x', 'distance (in the direction of diffusion)'), S('r', 'radius of the nucleus')]
D['B2g'] += [S('x', 'distance (in the direction of diffusion)')]
D['B3'] += [S('A,\\ B', 'points (temperature, composition) on the phase diagram', 'A | B', n=['s2'], g=None),
 S('C_B,\\ m_A,\\ m_B', 'composition of B (wt%); masses of A and B', 'C_B'),
 S('M', 'mass of the alloy'), S('W', 'weight fraction of a phase'),
 S('X,\\ X_\\alpha,\\ X_\\beta', 'a property of the alloy, of the α phase, of the β phase', 'X'),
 S('r', 'atomic radius'), S('T_1,\\ T_2', 'two temperatures on the diagram', 'T_1 | T_2')]
D['B3g'] += [S('C_i,\\ W_i', 'composition and weight fraction of phase \\(i\\)', 'C_i | W_i'), S('m', 'mass of alloy')]
D['B4'] += [S('\\mathbf n', 'slip-plane normal'), S('F_S', 'force along the slip direction \\(F\\cos\\lambda\\)'),
 S('L_0', 'reference particle spacing'), S('s', 'length along the bowed line'), S('\\mu m', 'micrometre', '\\mu')]
D['B4g'] += [S('\\alpha,\\ \\alpha\'', 'constant (≈ 0.5–1) in the line tension \\(T=\\alpha Gb^2\\)', '\\alpha'),
 S('d', 'grain size (diameter)'), S('n', 'number of dislocations in the pile-up'), S('s', 'length along the bowed line')]
D['B2'] += [S('r^*_{hom},\\ r^*_{het}', 'critical radius in the bulk / on a surface', 'r_{hom} | r_{het}'), S('d', 'differential (rate of change)', 'd')]
D['B2g'] += [S('d', 'differential (rate of change)', 'd')]
D['B5'] += [S('E_{alloy},\\ E_\\alpha,\\ V_\\alpha', 'modulus of the alloy; modulus and volume fraction of each phase', 'E_{alloy}'), S('T', 'temperature')]
D['B5g'] += [S('HB', 'Brinell hardness', 'HB | B')]
D['B6'] += [S('\\sigma_1,\\ \\sigma_2,\\ \\sigma_3', 'stress in case 1, 2, 3', '\\sigma_1 | \\sigma_2 | \\sigma_3'),
 S('F_{max},\\ F_{min}', 'largest and smallest load in the cycle', 'F_{max} | F_{min}'), S('m,\\ g', 'pendulum mass; gravitational acceleration', 'm | g')]
D['B6g'] += [S('\\sigma_1,\\ \\sigma_2,\\ \\sigma_3', 'stress in case 1, 2, 3', '\\sigma_1 | \\sigma_2 | \\sigma_3'),
 S('F,\\ F_{max},\\ F_{min},\\ A', 'load (largest, smallest) and cross-sectional area', 'F | F_{max} | F_{min} | A'),
 S('K,\\ K_2', 'stress-intensity factor \\(Y\\sigma\\sqrt{\\pi a}\\) (in case 2)', 'K | K_2'), S('m', 'Paris-law exponent'),
 S('R', 'stress ratio \\(\\sigma_{min}/\\sigma_{max}\\)'), S('d', 'differential (rate of change)', 'd')]
D['C1'] += [S('\\sigma_1,\\ \\sigma_2', 'the two stress steps', '\\sigma_1 | \\sigma_2'),
 S('\\varepsilon_1,\\ \\varepsilon_2,\\ \\varepsilon_\\infty', 'strains of the two elements; final (steady) strain', '\\varepsilon_1 | \\varepsilon_2 | \\varepsilon_{infty}'),
 S('K,\\ a', 'Mark–Houwink constants: \\([\\eta]=KM^a\\)', 'K | a'), S('c(t)', 'the plotted creep curve', 'c'),
 S('DP', 'degree of polymerisation'), S('d', 'differential (rate of change)', 'd'),
 S('e', 'nominal (engineering) strain'), S('i', 'size class number'), S('M', 'molecular weight of a chain')]
D['C1g'] += [S('a,\\ b,\\ c,\\ \\alpha,\\ \\beta,\\ \\gamma', 'edges and angles of the unit cell', 'a | b | c | \\alpha | \\beta | \\gamma'),
 S('A,\\ A_0', 'molar mass of the repeat unit; original area', 'A | A_0'), S('DP', 'degree of polymerisation'),
 S('e', 'nominal (engineering) strain'), S('i', 'size class number'), S('n', 'repeat units per unit cell')]
D['C2'] += [S('E_\\parallel,\\ E_\\perp', 'stiffness along / across the fibres (fibrils)', 'E_{parallel} | E_{perp}'),
 S('E_{quasi}', 'stiffness of a quasi-isotropic laminate'), S('\\sigma^*_{cl}', 'longitudinal tensile strength of the composite', '\\sigma_{cl}'),
 S('y', 'distance from the middle (neutral axis)')]
D['C2g'] += [S('E_\\parallel,\\ E_\\perp', 'stiffness along / across the fibres (fibrils)', 'E_{parallel} | E_{perp}'),
 S('E_{quasi}', 'stiffness of a quasi-isotropic laminate'), S('\\sigma^*_{cl}', 'longitudinal tensile strength of the composite', '\\sigma_{cl}'),
 S('t,\\ d', 'face thickness and distance between the faces of a sandwich panel', 't | d')]
_hnu = S('h\\nu', 'energy of one photon of light (Planck\'s constant × frequency)', 'h | \\nu')
D['C3'] += [_hnu, S('n,\\ p', 'n-type and p-type (labels)', 'n | p'), S('t', 'time per slice'), S('x_0,\\ y_0', 'coordinates of a point', 'x_0 | y_0')]
D['C3g'] += [_hnu, S('m,\\ I,\\ t,\\ M,\\ n,\\ F', 'plated mass = current × time × molar mass ÷ (electrons per ion × Faraday constant)', 't | n'),
 S('\\rho,\\ A', 'density of the coating; plated area', '\\rho | A'),
 S('C_{mould},\\ C_{print}', 'total cost by moulding / by printing', 'C_{mould} | C_{print}'),
 S('v,\\ d', 'laser scan speed; spot diameter', 'v | d'), S('x,\\ y', 'the two scan axes', 'x | y'), S('p', 'p-type (label)')]
D['C4'] += [S('E,\\ H', 'Young\'s modulus; hardness', 'E | H'), S('V^\\circ,\\ V^\\circ_{Cu},\\dots', 'standard electrode potential (of Cu, Fe, Zn)', 'V | V_{Cu} | V_{Fe} | V_{Zn}'),
 S('V^\\circ_{cathode},\\ V^\\circ_{anode}', 'standard potential of the cathode / anode', 'V_{cathode} | V_{anode}'),
 S('\\mu\\Omega\\,\\mathrm{cm}', 'micro-ohm centimetre (unit of resistivity)', '\\mu | \\Omega'), S('n', 'power in the material index')]
D['C4g'] += [S('A,\\ E', 'cross-sectional area; Young\'s modulus', 'A | E'), S('E,\\ H', 'Young\'s modulus; hardness', 'H'),
 S('M', 'material index (to be maximised)'), S('n', 'power in the material index'),
 S('V^\\circ_{cathode},\\ V^\\circ_{anode}', 'standard potential of the cathode / anode', 'V_{cathode} | V_{anode}')]
_ecell = S('E^0_{cell},\\ E^0_{cathode},\\ E^0_{anode}', 'standard cell voltage; standard potential of the cathode / anode', 'E_{cell} | E_{cathode} | E_{anode}')
D['C5'] += [_ecell, S('k_B,\\ T,\\ e', 'Boltzmann\'s constant, temperature, electron charge (\\(V_T=k_BT/e\\))', 'k_B | T | e')]
D['C5g'] += [_ecell, S('A,\\ G', 'cell area; light intensity (irradiance)', 'A | G'), S('i', 'gas number')]
D['PREV'] += [S('K,\\ M,\\ a', 'Mark–Houwink: \\([\\eta]=KM^a\\)', 'K | M | a'), S('T,\\ S', 'temperature; entropy', 'T | S'),
 S('V^*', 'activation volume', 'V'), S('\\alpha,\\ \\beta', 'the two solid phases', '\\alpha | \\beta'),
 S('\\varepsilon_\\infty', 'final (steady) strain', '\\varepsilon_{infty}'), S('c(t),\\ k_i,\\ t_i', 'unit creep curve; size and time of load step \\(i\\)', 'c | i | t_1'),
 S('d', 'dashpot (subscript)'), S('e', 'Euler\'s number'), S('k', 'Boltzmann\'s constant')]
