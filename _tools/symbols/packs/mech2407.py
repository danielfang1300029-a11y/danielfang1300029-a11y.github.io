# MECH2407 symbol dictionary. Entry: (tex, meaning, regex on raw LaTeX/HTML, scope 'm' maths only | 't' maths+text, [sections])
import re
def LEC(name):
    m = re.match(r'(?:note|guide)-([Cc]\d[a-c]?)\.html$', name)
    if m: return 'C'+m.group(1)[1:]
    if name == 'guide-prev.html': return 'PREV'
    return None

V = lambda L: r'\\vb\s*\{?\s*' + L + r'\b'          # bold vector \vb F / \vb{F}
X  = ('x,\\ y,\\ z', 'the input variables (coordinates)', sym('x') + '|' + sym('y'), 'm')
f_ = ('f', 'the function being studied', sym('f'), 'm')
pd = ('\\partial f/\\partial x', 'partial derivative: rate of change of \\(f\\) when only \\(x\\) moves (others held fixed)', r'\\partial|\\pd', 'm')
fx = ('f_x,\\ f_y', 'shorthand for \\(\\partial f/\\partial x\\), \\(\\partial f/\\partial y\\)', r'f_\{?[xyz]\b|f_[xyz]', 'm')
fxx= ('f_{xx},\\ f_{xy}', 'second partials: differentiate twice (\\(f_{xy}\\): first \\(x\\), then \\(y\\))', r'f_\{[xyz][xyz]\}', 'm')
grad=('\\nabla f', 'gradient \\((f_x,f_y,f_z)\\): points uphill, steepest', r'\\nabla\s*[fgh\\]|\\grad', 'm')
nab= ('\\nabla', '"del": the operator \\((\\partial_x,\\partial_y,\\partial_z)\\)', r'\\nabla', 'm')
ijk= ('\\mathbf i,\\ \\mathbf j,\\ \\mathbf k', 'unit vectors along \\(x,y,z\\)', r'\\ii|\\jj|\\kk', 'm')
r_v= ('\\mathbf r', 'position vector \\((x,y,z)\\) of a point', V('r'), 'm')
F_v= ('\\mathbf F', 'a vector field: an arrow attached to every point', V('F'), 'm')
MNP= ('M,\\ N,\\ P', 'components of \\(\\mathbf F=M\\mathbf i+N\\mathbf j+P\\mathbf k\\)', sym('M') + '|' + sym('N') + '|' + sym('P', '_'), 'm')
n_v= ('\\mathbf n', 'unit normal: length-1 arrow sticking straight out of a surface', V('n'), 'm')
th = ('\\theta', 'angle measured from the positive \\(x\\)-axis (polar/cylindrical)', r'\\theta', 'm')
r_ = ('r', 'distance from the \\(z\\)-axis (polar/cylindrical)', sym('r'), 'm')
rho= ('\\rho', 'distance from the origin (spherical)', r'\\rho', 'm')
phi= ('\\phi', 'angle down from the positive \\(z\\)-axis (spherical)', r'\\phi(?![a-z])', 'm')
J_ = ('J', 'Jacobian determinant: how much a small area/volume is stretched by the change of variables', sym('J') + r'|\\pd\{\(x,y|\\frac\{\\partial\(x', 'm')
dA = ('dA,\\ dV', 'small area / volume element', r'\bd[AV]\b|\\,d[AV]', 'm')
C_ = ('C', 'the curve (path) being integrated along', sym('C', '_'), 'm')
t_ = ('t', 'parameter: moves you along the curve/surface', sym('t'), 'm')
ds = ('ds', 'small length along the curve \\(=|\\mathbf r\'(t)|\\,dt\\)', r'\bds\b|\\,ds', 'm')
Sig= ('\\Sigma,\\ S', 'the surface', r'\\Sigma|' + sym('S', '_'), 'm')
dS = ('d\\sigma,\\ dS', 'small area element on the surface', r'd\\sigma|\bdS\b|\\,dS', 'm')
oint=('\\oint', 'integral round a closed curve', r'\\oint', 'm')
D_ = ('D', 'region of the plane being integrated over', sym('D', '_'), 'm')
calD=('\\mathcal D', 'region where the field is defined', r'\\mathcal\s*\{?D', 'm')
T_ = ('T', 'period: the function repeats after \\(T\\)', sym('T'), 'm')
L_ = ('L', 'half-period (\\(T=2L\\)) / length of the rod or string', sym('L'), 'm')
w_ = ('\\omega', 'angular frequency \\(=2\\pi/T\\)', r'\\omega', 'm')
a0 = ('a_0', 'twice the average value of \\(f\\) over a period', r'a_0|a_\{0\}', 'm')
an = ('a_n,\\ b_n', 'Fourier coefficients: how much \\(\\cos nt\\) / \\(\\sin nt\\) is in \\(f\\)', r'a_n|b_n|a_\{n\}|b_\{n\}', 'm')
n_ = ('n', 'harmonic number \\(1,2,3,\\dots\\)', sym('n'), 'm')
SN = ('S_N', 'partial sum: the series cut off after \\(N\\) terms', r'S_N|S_\{N\}', 'm')
E_ = ('E', 'square error between \\(f\\) and the cut-off series', sym('E'), 'm', ['s7','s8'])
sig= ('\\sum', 'add up the terms', r'\\sum', 'm')
u_ = ('u(x,t)', 'temperature (heat) or displacement (wave) at position \\(x\\), time \\(t\\)', sym('u', '_'), 'm')
ut = ('u_t,\\ u_x,\\ u_{xx}', 'partial derivatives of \\(u\\) in \\(t\\), \\(x\\), twice in \\(x\\)', r'u_\{?[tx]', 'm')
c2 = ('c^2', 'diffusivity (heat) / wave speed squared (wave)', r'c\^2', 'm')
FG = ('F(x)G(t)', 'separation of variables: a shape in \\(x\\) times an amplitude in \\(t\\)', r'F\(x\)|G\(t\)|G_n', 'm')
k_ = ('k', 'separation constant (its sign picks the solution type)', sym('k'), 'm')
p_ = ('p', '\\(\\sqrt{|k|}\\): how strong the pull/push in the ODE is', sym('p'), 'm')
uE = ('u_E', 'steady state: the temperature the rod settles to', r'u_E', 'm')
uh = ('\\hat u', 'transient part: dies away with time', r'\\hat\s*\{?u', 'm')
Bn = ('B_n,\\ D_n', 'constants in the series solution, found from the initial conditions', r'B_n|D_n|B_\{n\}|D_\{n\}', 'm')
lam= ('\\lambda', 'Lagrange multiplier', r'\\lambda', 'm')
Dd = ('D', 'discriminant \\(f_{xx}f_{yy}-f_{xy}^2\\) in the second-derivative test', sym('D'), 'm', ['s12','s13','s14'])
P0 = ('P_0,\\ (x_0,y_0)', 'the point you are working at', r'P_0|x_0|y_0', 'm')
uv = ('\\mathbf u', 'unit vector giving a direction', V('u'), 'm')
Duf= ('D_{\\mathbf u}f', 'directional derivative: slope of \\(f\\) in direction \\(\\mathbf u\\)', r'D_\{?\\vb', 'm')
RN = ('R_N', 'remainder: the error after \\(N\\) Taylor terms', r'R_N|R_\{N\}', 'm')
h_ = ('h,\\ k', 'small steps away from the point in \\(x\\), \\(y\\)', sym('h'), 'm', ['s10','s11'])
div= ('\\nabla\\cdot\\mathbf F', 'divergence: how much the field spreads out (source +, sink −)', r'\\nabla\s*\\cdot|\\operatorname\{div\}|\\div', 'm')
curl=('\\nabla\\times\\mathbf F', 'curl: how much the field swirls, and about which axis', r'\\nabla\s*\\times|\\operatorname\{curl\}', 'm')
ur = ('\\mathbf u_r,\\ \\mathbf u_\\theta', 'polar unit vectors: straight out, and round', r'u_r|u_\\theta|u_\{\\theta', 'm')
dot= ('\\dot r,\\ \\dot\\theta', 'rates of change with time', r'\\dot', 'm')
phis=('\\varphi', 'potential: scalar function with \\(\\nabla\\varphi=\\mathbf F\\)', r'\\varphi', 'm')

D = {
 'C1': [X, f_, pd, fx, fxx, P0, RN, h_, Dd, lam, uv, Duf, grad, ijk, th, r_],
 'C2': [X, f_, D_, dA, J_, r_, th, rho, phi,
        ('u,\\ v', 'new variables after a change of variables', sym('u') + '|' + sym('v'), 'm'),
        ('\\Psi_1,\\ \\Psi_2', 'bottom and top surfaces of a 3-D region', r'\\Psi', 'm'),
        ('\\iint,\\ \\iiint', 'double / triple integral', r'\\iiint|\\iint', 'm')],
 'C3a': [r_v, t_, F_v, MNP, ijk, nab, grad, div, curl, ur, dot, th, phis, f_],
 'C3b': [C_, t_, r_v, ds, F_v, MNP, ijk, oint, grad, phis,
         ('\\mathbf T', 'unit tangent: direction of travel along the curve', V('T'), 'm'),
         ('W', 'work done by the field along the curve', sym('W'), 'm')],
 'C3c': [F_v, MNP, phis, calD, Sig, dS, n_v, D_, oint, div, curl, ijk, C_, r_v,
         ('h(x,y,z)=0', 'equation describing the surface', r'h\(x,y,z\)|\bh_z', 'm')],
 'C4': [f_, t_, T_, L_, w_, a0, an, n_, SN, E_, sig,
        ('\\alpha_n,\\ \\beta_n', 'coefficients you are free to choose in the best-approximation problem', r'\\alpha_n|\\beta_n', 'm')],
 'C5': [u_, ut, X, t_, L_, c2, FG, k_, p_, uE, uh, Bn, n_, sig, an,
        ('f(x),\\ g(x)', 'initial shape and initial velocity / temperature at \\(t=0\\)', r'f\(x\)|g\(x\)', 'm')],
}
D['PREV'] = D['C1'] + [e for e in D['C3c'] + D['C5'] if e not in D['C1']]

# chapter-specific meanings
_t4=('t','the variable the function repeats in (usually time)',sym('t'),'m')
_L4=('L','half-period: the function repeats every \\(2L\\)',sym('L'),'m')
_x5=('x','position along the rod or string',sym('x'),'m')
_t5=('t','time',sym('t'),'m')
_L5=('L','length of the rod or string',sym('L'),'m')
D['C4']=[_t4 if e is t_ else _L4 if e is L_ else e for e in D['C4']]
D['C5']=[_x5 if e is X else _t5 if e is t_ else _L5 if e is L_ else e for e in D['C5']]
D['PREV'] = D['C1'] + [e for e in D['C3c'] + D['C5'] if e not in D['C1']]

# ===== 17 Dec 2026: every symbol on screen defined (audit.py) =====
import re as _re2
# partial-derivative subscripts: g_u, z_{xx}, w_\theta, ... (letters only, from the variable set)
_PDV = r'(?<![A-Za-z\\_^])[A-Za-z]\s*_\s*\{?(?:[xyzrsuvt]{1,3}|\\theta|\\phi|\\varphi)\}?(?![A-Za-z0-9])|\\(?:phi|varphi|psi|theta)\s*_\s*\{?[xyzrstuv]{1,2}\}?'
PD = ('g_u,\\ z_{xx},\\dots', 'subscript letters on a function = partial derivatives: \\(g_u=\\partial g/\\partial u\\), \\(z_{xx}=\\partial^2z/\\partial x^2\\), \\(g_{uv}\\): first \\(u\\) then \\(v\\)', _PDV, 'm')
_fun = S('g,\\ h,\\ p,\\ q,\\ w,\\ D,\\ E,\\ S,\\ F,\\ G', 'other functions, named where they are introduced (e.g. \\(f=g(r)\\), \\(w=xy^2\\), \\(f=S^2\\))', "g | h | p | q | w | D | E | S | F | G | g' | g'' | g''' | g'''' | p' | p'' | z'")
_abc = S('a,\\ b,\\ c,\\ k,\\ m,\\ n', 'constants (given numbers, a point \\((a,b)\\), a level \\(c\\), a slope \\(m\\), a parameter \\(k\\) or \\(n\\))', 'a | b | c | k | m | n')
D['C1'] += [PD, _fun, _abc,
 S('z', 'value of the function \\(z=f(x,y)\\) (height of the surface)'), S('t', 'parameter (e.g. time) along a path'),
 S('u,\\ v', 'new variables in a change of variables', 'u | v'), S('\\vb r_0,\\ z_0', 'position (height) of the point \\(P_0\\)', '\\vb r_0 | z_0'),
 S('\\vb v,\\ \\vb v_1,\\ \\vb v_2', 'direction / velocity vectors', '\\vb v | \\vb v_1 | \\vb v_2'),
 S('\\vb n,\\ n_1,\\ n_2,\\ n_3', 'normal vector and its components', '\\vb n | n_1 | n_2 | n_3'),
 S('\\vb u,\\ u_1,\\ u_2', 'unit direction vector and its components', 'u_1 | u_2'), S('\\vb u_r', 'unit vector along \\(r\\)'),
 S('D_{\\vb u}f', 'directional derivative along the unit vector \\(\\vb u\\)', 'D_{u}'),
 S('D', 'discriminant \\(f_{xx}f_{yy}-f_{xy}^2\\) of the second-derivative test', 'D', n=['s0', 's14', 'summary', 'mistakes', 'taster', 'find-mistake'], g=[]),
 S('\\alpha', 'angle between the gradient and the direction'), S('\\Delta', 'another symbol for the discriminant \\(D\\)'),
 S('\\delta t', 'small time step'), S('\\varphi,\\ Q,\\ \\epsilon_0', 'electric potential, charge, permittivity of free space', '\\varphi | Q | \\epsilon_0'),
 S('\\phi', 'any differentiable function of one variable'), S('A,\\ B', 'constants in \\(z=A\\ln r+B\\)', 'A | B'),
 S('d', 'derivative (single variable)'), S('i', '\\(\\sqrt{-1}\\)'), S('L', 'the polar Laplacian operator'),
 S('l', 'a straight line'), S('s', 'distance along the line / shorthand inside a root', 's'),
 S('N,\\ R\'_N,\\ R_3', 'number of terms; remainder of a Taylor series', "N | R'_N | R_3"),
 S('P,\\ Q', 'components of a vector field \\(P\\ii+Q\\jj\\) (or a point \\(P\\))', 'P | Q | P_x | Q_y'),
 S('R', 'the rest of the expression (named in that step)'), S('T', 'temperature'), S('V', 'volume'),
 S('x_1,\\dots,x_n', 'the \\(n\\) input variables', 'x_1 | x_2 | x_n'),
]
D['C2'] += [PD,
 S('a,\\ b,\\ c,\\ d,\\ k,\\ m,\\ n', 'constants: limits of integration, ellipse semi-axes, a slope \\(m\\), powers \\(m,n\\), a level \\(k\\)', 'a | b | c | d | k | m | n'),
 S('a_1,\\ b_1,\\ a_2,\\ b_2,\\ c_1,\\ c_2,\\ d_1,\\ d_2', 'coefficients and right-hand sides of the two pairs of boundary lines', 'a_1 | a_2 | b_1 | b_2 | c_1 | c_2 | d_1 | d_2'),
 S('A,\\ B,\\ C', 'coefficients of the tilted ellipse \\(Ax^2+Bxy+Cy^2\\le k\\) (or an area)', 'A | B | C'),
 S('\\alpha,\\ \\beta', 'the two angles bounding the region', '\\alpha | \\beta'),
 S('g_1,\\ g_2,\\ h_1,\\ h_2,\\ \\varphi_1,\\ \\varphi_2', 'lower and upper boundary curves of the region', 'g_1 | g_2 | h_1 | h_2 | \\varphi_1 | \\varphi_2'),
 S('g,\\ g\'', 'substitution function \\(x=g(u)\\) and its derivative', 'g'),
 S('\\Delta A,\\ \\Delta A_k,\\ \\Delta V_k', 'area / volume of a small piece (piece number \\(k\\))', '\\Delta A | \\Delta A_k | \\Delta V_k'),
 S('\\Delta x_k,\\ \\Delta y_k,\\ \\Delta z_k', 'side lengths of the \\(k\\)-th small box', '\\Delta x_k | \\Delta y_k | \\Delta z_k'),
 S('x_k,\\ y_k,\\ z_k,\\ c_k', 'sample point chosen in the \\(k\\)-th piece', 'x_k | y_k | z_k | c_k'),
 S('x_0,\\dots,x_n,\\ x_{k-1}', 'division points of \\([a,b]\\)', 'x_0 | x_1 | x_2 | x_n | x_{k-1}'),
 S('x_1,\\ x_2,\\ y_1,\\ y_2,\\ z_1,\\ z_2', 'limits of a box', 'y_1 | y_2 | z_1 | z_2'),
 S('\\vb a,\\ \\vb b', 'the two sides of the small parallelogram the map makes', '\\vb a | \\vb b'),
 S('p,\\ q,\\ r,\\ s', 'entries of a 2×2 matrix', 'p | q | s'), S('s,\\ c', 'shorthand for \\(\\sin\\theta\\), \\(\\cos\\theta\\)', 's'),
 S('\\lambda', 'scale factor after the linear map'), S('e', 'Euler\'s number'), S('h', 'height of the pipe'),
 S('I', 'value of the integral'), S('M', 'mass'), S('O', 'origin'), S('P', 'a point'), S('Q', 'charge of the nucleus'),
 S('R', 'the region of integration'), S('S,\\ dS', 'surface / area element', 'S'), S('t', 'integration variable'),
 S('U,\\ V', 'the transformed (\\(u,v\\)) plane; volume', 'U | V'), S('u_0,\\ v_0', 'chosen values of \\(u\\), \\(v\\)', 'u_0 | v_0'),
 S('w', 'substitution variable'), S('z,\\ z_0', 'height; a fixed height', 'z | z_0'),
]
_XYZ = S('x,\\ y,\\ z', 'coordinates of a point', 'x | y | z')
_vecs = S('\\vb a,\\ \\vb b,\\ \\vb c,\\ \\vb u,\\ \\vb v,\\ \\vb w', 'general vectors (constant unless they depend on \\(t\\))', '\\vb a | \\vb b | \\vb c | \\vb u | \\vb v | \\vb w | \\vb d')
_comp = S('a_1,\\ a_2,\\ a_3,\\ v_1,\\ v_2,\\ v_3,\\dots', 'components of \\(\\vb a\\), \\(\\vb b\\), \\(\\vb v\\), \\(\\vb w\\)', 'a_1 | a_2 | a_3 | b_1 | b_2 | b_3 | v_1 | v_2 | v_3 | w_1 | w_2 | w_3')
D['C3a'] += [PD, _XYZ, _vecs, _comp,
 S('r', 'distance from the origin \\(|\\vb r|\\)'), S('\\vb R', 'position vector written in polar coordinates'),
 S("\\vb a',\\ \\vb b',\\ \\vb v',\\ \\vb G'", 'derivatives of the vector functions', "\\vb a' | \\vb b' | \\vb v' | \\vb G'"),
 S('\\vb e_r', 'unit vector along \\(r\\) (other name for \\(\\vb u_r\\))'), S('\\ddot r', 'second time derivative of \\(r\\)'),
 S('\\phi,\\ \\psi,\\ f,\\ g,\\ h', 'scalar fields (functions of position)', '\\phi | \\psi | g | h | h\''),
 S('\\vb F,\\ \\vb G,\\ \\vb A,\\ \\vb E,\\ \\vb H,\\ \\vb J', 'vector fields (\\(\\vb E\\): electric field, \\(\\vb H\\): magnetic field, \\(\\vb J\\): current density)', '\\vb G | \\vb A | \\vb E | \\vb H | \\vb J'),
 S('\\vec\\omega', 'angular velocity vector'), S('\\epsilon_0', 'permittivity of free space'),
 S('f_1,\\ f_2,\\ f_3,\\ f_k', 'component functions of a vector function', 'f_1 | f_2 | f_3 | f_k'),
 S('t,\\ t_0,\\ t_1,\\dots,t_n,\\ t_i', 'parameter(s) of the curve', 't_0 | t_1 | t_2 | t_n | t_i'),
 S('a,\\ b,\\ c,\\ C,\\ n', 'constants (limits \\(t=a\\) to \\(b\\); constants of integration; a power \\(n\\))', 'a | b | c | C | n'),
 S('\\delta x,\\ \\delta y,\\ \\delta z', 'sides of the small box', '\\delta x | \\delta y | \\delta z'),
 S("A,\\ B,\\ C,\\ D,\\ A',\\dots", 'corners of the small box', "A | B | D | A' | B' | C' | D'"),
 S('D', 'domain of the field (a set of points)', 'D', n=['s4', 's6'], g=[]),
 S('P,\\ Q,\\ P_r,\\ Q_r,\\ v_r,\\ v,\\ w', 'field components (Cartesian / polar) in the example', 'Q | P_r | Q_r | v_r | v | w'),
 S('R', 'radius of the sphere'), S('O', 'origin'), S('T', 'temperature field'), S('s', 'arc length'),
 S("x',\\ y',\\ z'", 'derivatives with respect to the parameter', "x' | y' | z'"), S('X', 'the \\(X\\)-axis'),
 S('d', 'derivative'), S('p', 'a point'), S('\\alpha', 'angle between the gradient and the direction'),
]
D['C3b'] += [PD, _XYZ,
 S('\\bar x,\\ \\bar y,\\ \\bar z', 'centre of mass of the wire', '\\bar x | \\bar y | \\bar z'),
 S('\\Delta s,\\ \\Delta s_k,\\ s', 'arc length (of a small piece, of piece \\(k\\))', '\\Delta s | \\Delta s_k | s'),
 S('\\Delta x,\\ \\Delta y,\\ \\Delta z', 'components of the small chord \\(\\Delta\\vb r\\)', '\\Delta x | \\Delta y | \\Delta z'),
 S("\\dot x,\\ x',\\dots", 'derivatives of the coordinates with respect to the parameter \\(t\\)', "\\dot x | \\dot y | \\dot z | x' | y' | z'"),
 S('\\rho', 'density of the wire (mass per length)'), S('M,\\ m,\\ G', 'mass of the wire; point mass; gravitational constant', 'm | G'),
 S("\\vb p,\\ \\vb q,\\ \\vb q'", 'position vectors of the end points \\(P\\), \\(Q\\); reversed path and its derivative', "\\vb p | \\vb q | \\vb q'"),
 S('A,\\ B,\\ C,\\ P,\\ Q', 'labelled points on the path', 'A | B | Q'), S('C_1,\\ C_2,\\ C_3', 'pieces of the path', 'C_1 | C_2 | C_3'),
 S('P_0,\\ P_1,\\dots,P_n,\\ P_k,\\ P_{k-1}', 'division points along the curve', 'P_0 | P_1 | P_k | P_n | P_{k-1}'),
 S('x_k,\\ y_k,\\ z_k,\\ k,\\ n', 'sample point in piece \\(k\\); number of pieces', 'x_k | y_k | z_k | k | n'),
 S('x_0,\\ y_0,\\ z_0,\\ x_1,\\ y_1,\\ z_1', 'start and end points', 'x_0 | y_0 | z_0 | x_1 | y_1 | z_1'),
 S('a,\\ b,\\ c,\\ R', 'parameter limits; helix radius and pitch constant; circle radius', 'a | b | c | R'),
 S("f,\\ g,\\ h,\\ F,\\ F',\\ f',\\ g'", 'scalar functions (the integrand; the curve \\(y=g(x)\\) or \\(x=h(y)\\); \\(F(t)\\) along the path) and their derivatives', "f | g | h | F | F' | f' | g'"),
 S('F_1,\\ F_2,\\ F_3', 'components of \\(\\vb F\\)', 'F_1 | F_2 | F_3'), S('u', 'substitution variable'), S('d', 'differential'),
]
D['C3c'] += [PD, _XYZ,
 S('a,\\ b,\\ c,\\ k,\\ \\alpha,\\ \\beta', 'constants (unknown constants to find; a radius \\(a\\))', 'a | b | c | k | \\alpha | \\beta'),
 S('\\delta,\\ \\delta x,\\ \\delta y,\\ \\delta t', 'small size / small steps', '\\delta | \\delta x | \\delta y | \\delta t'),
 S('\\Delta S_1,\\dots,\\Delta S_n,\\ \\Delta S_i,\\ \\Delta V', 'areas of the small surface patches; a small volume', '\\Delta S_1 | \\Delta S_i | \\Delta S_n | \\Delta V'),
 S('x_i,\\ y_i,\\ z_i,\\ x_k,\\ y_k,\\ z_k,\\ i,\\ n', 'sample point on patch \\(i\\); number of patches', 'x_i | y_i | z_i | x_k | y_k | z_k | i | n'),
 S('\\ell_1,\\ \\ell_2,\\ \\gamma', 'sides of a tilted rectangle; angle between the normal and \\(\\kk\\)', '\\ell_1 | \\ell_2 | \\gamma'),
 S('\\epsilon_0,\\ \\mu_0', 'permittivity and permeability of free space', '\\epsilon_0 | \\mu_0'),
 S('q,\\ \\rho_e', 'electric charge; charge density', 'q | \\rho_e'),
 S('\\vb E,\\ \\vb B,\\ \\vb H,\\ \\vb J,\\ \\vb q,\\ \\vb v', 'electric field, magnetic flux density, magnetic field, current density, heat flux, fluid velocity', '\\vb E | \\vb B | \\vb H | \\vb J | \\vb q | \\vb v'),
 S('\\vb a,\\ \\vb b', 'two general vectors', '\\vb a | \\vb b'),
 S('\\vb F_1,\\ \\vb F_2,\\ \\vb G,\\ G_1,\\ G_2,\\ G_3', 'vector fields in the question; components of \\(\\vb G=\\operatorname{curl}\\vb F\\)', '\\vb F_2 | \\vb G | G_1 | G_2 | G_3'),
 S('F_1,\\ F_2,\\ F_3', 'components of \\(\\vb F\\)', 'F_1 | F_2 | F_3'),
 S('\\vec F,\\ \\vec r,\\ \\vec r\',\\ \\hat i,\\ \\hat j,\\ \\hat k,\\ \\hat n,\\ d\\sigma', 'other papers\' notation for \\(\\vb F\\), \\(\\vb r\\), \\(\\vb r\'\\), \\(\\ii,\\jj,\\kk\\), \\(\\vb n\\), \\(dS\\)', "\\vec F | \\vec r | \\vec r' | \\hat i | \\hat j | \\hat k | \\hat n | \\sigma"),
 S('\\vb n_1,\\ \\vb n_2,\\ \\vb n_3,\\ \\vb n_i', 'unit normals of the separate faces', '\\vb n_1 | \\vb n_2 | \\vb n_3 | \\vb n_i'),
 S('\\vb P_\\phi,\\ \\vb P_\\theta,\\ \\vb P_z,\\ \\vb p', 'how the surface point moves when one parameter changes (tangent vectors)', '\\vb P_\\phi | \\vb P_\\theta | \\vb P_z | \\vb p | \\vb P_{\\phi} | \\vb P_{\\theta}'),
 S('\\theta,\\ \\phi,\\ \\rho,\\ r', 'cylindrical / spherical coordinates (angle round \\(z\\), angle down from \\(z\\), distance from origin, distance from axis)', '\\theta | \\phi | \\rho | r'),
 S("f,\\ g,\\ h,\\ f',\\ g',\\ h'", 'functions: the surface \\(z=f(x,y)\\) or the potential; the integrand \\(g\\); leftover functions of one variable in the potential recipe', "f | g | h | f' | g' | h'"),
 S('A,\\ B,\\ P,\\ Q,\\ O', 'start and end points of the path; origin', 'A | B | Q | O'),
 S('C_1,\\ C_2', 'two paths from \\(A\\) to \\(B\\)', 'C_1 | C_2'), S('S_1,\\ S_2', 'the dome and the flat base', 'S_1 | S_2'),
 S('R', 'radius / the projected region'), S('V,\\ V_{hemi}', 'the solid region; volume of the hemisphere', 'V | V_{hemi}'),
 S('W', 'work done'), S('m', 'mass'), S('e', 'Euler\'s number'), S('s,\\ t,\\ u', 'parameters / substitution variables', 's | t | u'),
 S('z_0', 'height of the boundary circle'), S('p', 'a point'), S('d', 'differential'),
]
D['C4'] += [
 S('\\alpha,\\ \\beta,\\ \\alpha_1,\\ \\beta_1,\\ \\beta_2', 'constants in a combination of functions; coefficients chosen in the best approximation', '\\alpha | \\beta | \\alpha_1 | \\beta_1 | \\beta_2'),
 S('a_0,\\ a_1,\\ a_2,\\dots,b_1,\\ b_2,\\dots', 'Fourier coefficients: how much of each cosine / sine tone is in \\(f\\)', 'a_1 | a_2 | a_m | a_{2k} | a_{2k-1} | b_0 | b_1 | b_2 | b_3 | b_4 | b_m'),
 S('A_0,\\ A_n,\\ B_n,\\ C_n,\\ c_n', 'Fourier coefficients in other papers\' notation; amplitude \\(c_n=\\sqrt{a_n^2+b_n^2}\\)', 'A_0 | A_n | B_n | C_n | c_n'),
 S('\\phi_n', 'phase of the \\(n\\)-th wave'), S('A,\\ B', 'constants in the target form \\(A+B\\sum\\dots\\)', 'A | B'),
 S('a,\\ b,\\ c,\\ d,\\ D', 'interval ends; a shift; a length', 'a | b | c | d | D'),
 S('k,\\ m,\\ p,\\ N', 'whole numbers (index \\(n=2k-1\\); a fixed \\(m\\); \\(p=n\\pm m\\); number of tones \\(N\\))', 'k | m | p | N'),
 S('C,\\ S', 'the two integrals being solved for (cos and sin)', 'C | S'),
 S('E,\\ E_{min}', 'error of the approximation (its smallest value); a rectified wave \\(E(t)\\)', 'E | E_{min}'),
 S('f_1,\\ f_2,\\ f_{1,2}', 'even and odd extensions of \\(f\\)', 'f_1 | f_2 | f_{1,2}'),
 S("g,\\ g'',\\ h", 'other periodic functions', "g | g'' | h"),
 S('S_1,\\ s_1,\\ s_2,\\dots,s_k', 'partial sums: the series cut off after 1, 2, …, \\(k\\) terms', 'S_1 | s_1 | s_2 | s_3 | s_7 | s_k'),
 S('s', 'substitution \\(s=\\omega t\\)'), S('t_0', 'a point where \\(f\\) jumps'),
 S('u,\\ v', 'the two parts in integration by parts', 'u | v'),
 S('\\vb v,\\ v_1,\\ v_2,\\ v_3', 'a vector and its components (analogy)', '\\vb v | v_1 | v_2 | v_3'), S('x', 'variable (in reduction formulas)'),
]
_coef = 'A | B | C | D | A_0 | B_0 | B_1 | B_2 | B_3 | B_4 | B_m | B_q | B_{10} | C_1 | C_2 | C_4 | C_n | D_1 | a_0 | a_1 | a_3 | a_4 | a_5 | a_m | a_{10} | a_{15} | b_0 | b_1 | b_2 | b_3 | b_4 | b_m | c_0'
_sep = "F | F' | F'' | F_0 | F_1 | F_n | G | G' | G'' | G_0 | X | X' | X'' | X_n | T | T' | T_n | Y | Y'' | Y_0 | Y_1 | Y_2 | Y_n | H | u_n | P | Q"
D['C5'] += [PD,
 S('A,\\ B,\\ C,\\ D,\\ A_0,\\ B_n,\\ C_n,\\ a_n,\\ b_n,\\dots', 'constants / series coefficients, fixed by the boundary and starting conditions', _coef),
 S('F(x),\\ G(t),\\ X,\\ T,\\ Y,\\ F_n,\\ G_n,\\dots', 'separated factors of \\(u\\): a shape in space times a factor in time (\\(n\\)-th allowed one); primes are derivatives', _sep),
 S('\\lambda', 'separation constant (both sides equal it)'), S('\\mu,\\ \\mu_n,\\ \\mu_m,\\ p,\\ p_n', 'allowed spatial frequencies', '\\mu | \\mu_n | \\mu_m | p_n'),
 S('\\delta_{nm}', 'Kronecker delta: 1 if \\(n=m\\), 0 otherwise'),
 S('\\alpha,\\ \\beta', 'given amplitudes (or constants in reduction formulas)', '\\alpha | \\beta'),
 S('\\omega', 'angular frequency \\(2\\pi/T\\)'), S('\\rho,\\ s,\\ K,\\ q,\\ q_x', 'density, specific heat, thermal conductivity; heat flux and its \\(x\\)-rate', '\\rho | s | K | q | q_x'),
 S('\\tau', 'tension in the string'),
 S('\\theta,\\ U,\\ V,\\ v,\\ w,\\ y', 'the unknown (or substituted) function in that PDE', '\\theta | U | V | v | w | y'),
 S("y',\\ y''", 'first and second derivatives of \\(y\\)', "y'"),
 S('a,\\ b,\\ c,\\ d,\\ h,\\ k,\\ m,\\ N', 'constants (wave speed \\(c\\) or \\(a\\), diffusivity \\(k\\), a rectangle size \\(a,b\\), a height \\(h\\), whole numbers \\(m,N\\))', 'a | b | c | d | h | k | m | N'),
 S('u_1,\\ u_2', 'fixed end temperatures'), S('f,\\ g', 'starting shape and starting velocity', 'f | g'),
 S('t_0,\\ x_0', 'a fixed time / position', 't_0 | x_0'), S('r,\\ i', 'trial exponent; \\(\\sqrt{-1}\\)', 'r | i'),
]
D['PREV'] += [PD,
 S('a,\\ b,\\ c', 'semi-axes of the ellipsoid; constants', 'a | b | c'),
 S('g', 'constraint function \\(g=c\\) (Lagrange multipliers) / a function of one variable'),
 S('s', 'the common value of the three ratios'), S('V,\\ V_{max}', 'volume of the box (largest)', 'V | V_{max}'), _XYZ,
 S('M,\\ N,\\ M_x,\\ N_y,\\ N_x,\\ M_y', 'components of \\(\\vb F=M\\ii+N\\jj\\) and their partial derivatives (Green\'s theorem)', 'M_x | N_y | N_x | M_y'),
 S('R,\\ A,\\ C_1,\\ C_2', 'region inside the curve; its area; the two pieces of the boundary', 'R | A | C_1 | C_2'), S('d', 'differential'),
 S('\\alpha,\\ \\beta', 'constants in the rearranged PDE', '\\alpha | \\beta'), S('\\psi', 'given boundary function'),
 S('A,\\ B,\\ A_0,\\ B_0,\\ A_n,\\ a_0,\\ a_{2m},\\ c_1,\\ c_n,\\ m', 'constants / series coefficients', 'B | A_0 | B_0 | A_n | a_0 | a_{2m} | c_1 | c_n | m'),
 S("F,\\ G,\\ X,\\ T,\\ Y,\\ H,\\ K,\\ X_n,\\ T_n,\\ Y_n,\\dots", 'separated factors (shape in space × factor in time) and leftover functions of one variable; primes are derivatives',
   "F | F' | F'' | G | G' | X | X' | X'' | X_0 | X_n | T | T' | T_0 | T_n | Y | Y'' | Y_0 | Y_1 | Y_2 | Y_n | H | K | K'"),
 S('U,\\ V,\\ v,\\ w,\\ w_p', 'the unknown (or substituted) function; particular solution', 'U | V | v | w | w_p'),
 S('q', 'given function of \\(x\\)'),
]
